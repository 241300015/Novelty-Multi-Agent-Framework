import { lazy, Suspense, useEffect, useRef, useState } from 'react';
import { useLocation, useSearchParams } from 'react-router-dom';
import { ArrowLeft, BookOpen, Check, ChevronLeft, RotateCcw } from 'lucide-react';
import { api, normalizeError, runFailureMessage } from '../api/client';
import { UploadView } from '../features/upload/UploadView';
import { loadRecentRuns, removeRecentRun, saveRecentRun, type RecentRunItem } from '../features/upload/recentRuns';
import { useRun } from '../features/run-progress/useRun';
import { ProgressView } from '../features/run-progress/ProgressView';
import { ReportView } from '../features/report/ReportView';
import { Landing } from '../features/home/Landing';
import { SiteFooter, SiteHeader, type Section } from './SiteHeader';

const ReferenceView = lazy(() => import('../features/reference/ReferenceView'));
const ResourceReportView = lazy(() => import('../features/report/ResourceReportView').then(m => ({ default: m.ResourceReportView })));

const pageTitles: Record<Section, string> = {
  home: '多智能体论文查新系统', workspace: '查新工作台', example: '示例报告', guide: '使用指南',
};

export default function App() {
  const [params, setParams] = useSearchParams();
  const location = useLocation();
  const id = params.get('run');
  const resourceId = params.get('report_resource_id');
  const page = params.get('page');
  const section: Section = id || resourceId || page === 'workspace' ? 'workspace'
    : page === 'example' || page === 'guide' ? page : 'home';
  const [lastWorkspace, setLastWorkspace] = useState('?page=workspace');
  const [paper, setPaper] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [submissionUncertain, setSubmissionUncertain] = useState(false);
  const [serviceDegraded, setServiceDegraded] = useState(false);
  const [recentRuns, setRecentRuns] = useState<RecentRunItem[]>(loadRecentRuns);
  const controller = useRef<AbortController | null>(null);
  const main = useRef<HTMLElement>(null);
  const { snapshot, error, reconnecting, retry } = useRun(resourceId ? null : id);
  const run = snapshot?.task_id === id ? snapshot : null;
  const unfinished = run?.report?.has_incomplete_reviews ?? run?.result?.report.conclusions.some(c => c.incomplete_reason && c.incomplete_reason !== 'semantic_evidence');
  const readingReport = run?.status === 'succeeded' && params.get('view') === 'report';
  const status = error ? 'failed' : run?.status;

  useEffect(() => {
    if (section === 'workspace') setLastWorkspace(location.search);
    document.title = 'XNovelty · ' + pageTitles[section];
  }, [section, location.search]);

  useEffect(() => {
    main.current?.focus({ preventScroll: true });
    if (!window.location.hash) window.scrollTo(0, 0);
  }, [section, id, resourceId, readingReport, status]);

  useEffect(() => () => controller.current?.abort(), []);

  useEffect(() => {
    if (error?.status === 404 && id) {
      setRecentRuns(removeRecentRun(id));
    }
  }, [error?.status, id]);

  useEffect(() => {
    if (section !== 'workspace' || id || resourceId) return;
    const healthController = new AbortController();
    api.getHealth(healthController.signal)
      .then(health => {
        if (!healthController.signal.aborted) setServiceDegraded(health.status === 'degraded');
      })
      .catch(() => {
        // Ignore unavailable health responses in offline or mocked environments.
      });
    return () => healthController.abort();
  }, [section, id, resourceId]);

  function openUpload() {
    setParams({ page: 'workspace' });
  }

  function restart() {
    setPaper(null);
    setSubmitError(null);
    setSubmissionUncertain(false);
    openUpload();
  }

  async function submit() {
    if (!paper || controller.current || submissionUncertain) return;
    const request = new AbortController();
    controller.current = request;
    setBusy(true);
    setSubmitError(null);
    try {
      // getRandomValues also works over HTTP on a local network.
      const submissionId = Array.from(crypto.getRandomValues(new Uint8Array(16)),
        byte => byte.toString(16).padStart(2, '0')).join('');
      const next = await api.createRun(paper, request.signal, submissionId);
      if (request.signal.aborted) return;
      setRecentRuns(saveRecentRun({ task_id: next.task_id, filename: paper.name, created_at: next.created_at }));
      const target = new URLSearchParams({ run: next.task_id });
      setPaper(null);
      setLastWorkspace('?' + target.toString());
      // A guide or example opened during upload can stay on screen.
      if (new URLSearchParams(window.location.search).get('page') === 'workspace') setParams(target);
    } catch (cause) {
      if (request.signal.aborted) return;
      const failure = normalizeError(cause);
      const uncertain = failure.code === 'timeout' || failure.code === 'network';
      setSubmissionUncertain(uncertain);
      setSubmitError(uncertain ? '未能确认提交结果。任务可能已创建，请联系服务管理员确认后再提交，以免重复。' : failure.message);
    } finally {
      controller.current = null;
      if (!request.signal.aborted) setBusy(false);
    }
  }

  function renderWorkspace() {
    if (resourceId) {
      return <Suspense fallback={<p role="status">正在加载恢复报告…</p>}>
        <ResourceReportView key={resourceId} id={resourceId} onClose={() => setParams({})}/>
      </Suspense>;
    }
    if (!id) {
      return <UploadView paper={paper} references={[]} onFiles={file => {
        setPaper(file);
        if (!submissionUncertain) setSubmitError(null);
      }} onSubmit={() => void submit()} busy={busy} submitBlocked={submissionUncertain} error={submitError}
        serviceDegraded={serviceDegraded} recentRuns={recentRuns}
        onOpenRecent={taskId => setParams({ run: taskId })}
        onRemoveRecent={taskId => setRecentRuns(removeRecentRun(taskId))}/>;
    }
    if (status === 'failed') {
      const canRetryQuery = Boolean(error && error.status !== 404);
      return <section className="panel failure">
        {canRetryQuery && <div className="task-panel-nav">
          <button type="button" className="reader-action" onClick={restart}><ChevronLeft size={18} aria-hidden="true"/>返回工作台</button>
        </div>}
        <p className="eyebrow">本次查新未能完成</p>
        <h1>{error?.status === 404 ? '任务已失效' : '暂时遇到问题'}</h1>
        <p role="alert">{error?.message ?? runFailureMessage(run?.error ?? null)}</p>
        <p className="task-id">任务编号 {id}</p>
        <div className="task-panel-actions">
          {canRetryQuery
            ? <button type="button" className="primary" onClick={retry}><RotateCcw size={18} aria-hidden="true"/>重新查询任务</button>
            : <button type="button" className="primary" onClick={restart}><ArrowLeft size={18} aria-hidden="true"/>返回查新工作台</button>}
        </div>
      </section>;
    }
    if (readingReport && run) {
      return <ReportView key={id} run={run} onClose={() => setParams({ run: id })}/>;
    }
    if (status === 'succeeded') {
      return <section className="panel completion">
        <div className="task-panel-nav">
          <button type="button" className="reader-action" onClick={restart}><ChevronLeft size={18} aria-hidden="true"/>返回工作台</button>
        </div>
        <div className="success-mark"><Check size={36}/></div>
        <p className="eyebrow">本次查新流程已结束</p>
        <h1>{unfinished ? '部分核验未完成' : '查新完成'}</h1>
        {unfinished && <p>报告包含未完成的核验，请查看各查新点的原因与证据范围。</p>}
        <div className="task-panel-actions">
          <button type="button" className="primary" onClick={() => setParams({ run: id, view: 'report' })}><BookOpen size={18} aria-hidden="true"/>查看查新报告</button>
        </div>
      </section>;
    }
    return <ProgressView key={id} snapshot={run} reconnecting={reconnecting} onBackToWorkspace={openUpload}/>;
  }

  const inTaskView = section === 'workspace' && Boolean(id || resourceId);
  const headerWorkspaceLink = inTaskView ? '?page=workspace' : lastWorkspace;

  return <div className="app-shell" onDragOver={e => e.preventDefault()} onDrop={e => e.preventDefault()}>
    <a className="skip-link" href="#content">跳至主要内容</a>
    {section !== 'home' && <SiteHeader section={section} workspaceLink={headerWorkspaceLink} workspaceCurrent={section === 'workspace' && !inTaskView}/>}
    <main ref={main} id="content" tabIndex={-1} className={section === 'workspace' ? 'workspace' : section === 'home' ? 'home-main' : 'reference-main'}>
      {section === 'home' && <Landing onStart={openUpload}/>}
      {(section === 'example' || section === 'guide') && (
        <Suspense fallback={<p role="status">正在加载页面…</p>}>
          <ReferenceView mode={section} onStart={openUpload}/>
        </Suspense>
      )}
      {section === 'workspace' && renderWorkspace()}
    </main>
    {section !== 'home' && <SiteFooter/>}
  </div>;
}
