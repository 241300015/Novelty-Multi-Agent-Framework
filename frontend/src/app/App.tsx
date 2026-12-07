import { useEffect, useRef, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { ArrowRight, Check, RotateCcw } from 'lucide-react';
import { api, normalizeError } from '../api/client';
import type { Phase } from '../api/contracts';
import { UploadView } from '../features/upload/UploadView';
import { loadRecentRuns, saveRecentRun, type RecentRunItem } from '../features/upload/recentRuns';
import { useRun } from '../features/run-progress/useRun';
import { ProgressView, type UiStyle } from '../features/run-progress/ProgressView';
import { ReportView } from '../features/report/ReportView';
import { ResourceReportView } from '../features/report/ResourceReportView';

type Palette = 'default' | 'lilac';

function readStoredStyle(): UiStyle {
  try {
    return window.localStorage.getItem('novelty.ui_style') === 'google' ? 'google' : 'apple';
  } catch {
    return 'apple';
  }
}

function readStoredPalette(style: UiStyle): Palette {
  if (style === 'google') return 'default';
  try {
    return window.localStorage.getItem('novelty.ui_palette') === 'lilac' ? 'lilac' : 'default';
  } catch {
    return 'default';
  }
}

export default function App() {
  const [params, setParams] = useSearchParams();
  const id = params.get('run');
  const resourceId = params.get('report_resource_id');

  const [uiStyle, setUiStyle] = useState<UiStyle>(readStoredStyle);
  const [palette, setPalette] = useState<Palette>(() => readStoredPalette(readStoredStyle()));
  const [localPhase, setPhase] = useState<Phase>('landing');
  const [paper, setPaper] = useState<File | null>(null);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [submissionUncertain, setSubmissionUncertain] = useState(false);
  const [recentRuns, setRecentRuns] = useState<RecentRunItem[]>(loadRecentRuns);

  const submitting = useRef(false);
  const controller = useRef<AbortController | null>(null);
  const main = useRef<HTMLElement>(null);
  const celebrated = useRef(new Set<string>());

  const { snapshot, error, reconnecting, retry } = useRun(resourceId ? null : id);
  const unfinished =
    snapshot?.result?.report.conclusions.some(
      c => c.incomplete_reason && c.incomplete_reason !== 'semantic_evidence'
    ) ?? false;

  const phase: Phase = resourceId
    ? 'previewing'
    : id
      ? error
        ? 'failed'
        : snapshot?.status === 'succeeded' && params.get('view') === 'report'
          ? 'previewing'
          : snapshot?.status ?? 'running'
      : localPhase;

  const animateSuccess = Boolean(id && !celebrated.current.has(id));

  useEffect(() => {
    document.body.dataset.style = uiStyle;
    document.body.dataset.palette = uiStyle === 'google' ? 'default' : palette;
    try {
      window.localStorage.setItem('novelty.ui_style', uiStyle);
      window.localStorage.setItem('novelty.ui_palette', uiStyle === 'google' ? 'default' : palette);
    } catch {
      // Ignore storage failures.
    }
  }, [uiStyle, palette]);

  useEffect(() => {
    if (phase === 'succeeded' && id) {
      celebrated.current.add(id);
    }
  }, [phase, id]);

  useEffect(() => {
    main.current?.focus();
  }, [phase]);

  useEffect(() => () => controller.current?.abort(), []);

  const selectStyle = (next: UiStyle) => {
    setUiStyle(next);
    if (next === 'google') {
      setPalette('default');
    }
  };

  const restart = () => {
    setParams({});
    setPhase('editing');
    setSubmitError(null);
    setSubmissionUncertain(false);
  };

  const returnHome = () => {
    controller.current?.abort();
    submitting.current = false;
    setParams({});
    setPaper(null);
    setSubmitError(null);
    setSubmissionUncertain(false);
    setPhase('landing');
  };

  const submit = async () => {
    if (!paper || submitting.current || submissionUncertain) return;
    const requestController = new AbortController();
    submitting.current = true;
    setPhase('submitting');
    setSubmitError(null);
    controller.current = requestController;
    try {
      const next = await api.createRun(paper, requestController.signal, crypto.randomUUID());
      if (requestController.signal.aborted) return;
      saveRecentRun({ task_id: next.task_id, filename: paper.name, created_at: next.created_at });
      setRecentRuns(loadRecentRuns());
      setParams({ run: next.task_id });
      setPhase('editing');
      setPaper(null);
      setSubmissionUncertain(false);
    } catch (cause) {
      if (!requestController.signal.aborted) {
        const failure = normalizeError(cause);
        if (failure.code === 'timeout' || failure.code === 'network') {
          setSubmissionUncertain(true);
        }
        setSubmitError(
          failure.code === 'timeout' || failure.code === 'network'
            ? '未能确认提交结果。任务可能已创建，请联系服务管理员确认后再提交，以免重复。'
            : failure.message
        );
        setPhase('editing');
      }
    } finally {
      submitting.current = false;
    }
  };

  return (
    <div onDragOver={e => e.preventDefault()} onDrop={e => e.preventDefault()}>
      <div className="refraction-bg" aria-hidden="true">
        <div className="blob blob-1" />
        <div className="blob blob-2" />
      </div>

      <header className="app-header">
        <button type="button" className="brand-btn" onClick={returnHome}>
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <rect x="4" y="5" width="12" height="15" rx="3" fill="var(--decor)" opacity="0.65" />
            <rect x="8" y="3.5" width="12" height="15" rx="3" stroke="var(--ink)" strokeWidth="1.6" fill="var(--bg)" />
            <path d="M11 8.5H17M11 11.5H15.5" stroke="var(--ink)" strokeWidth="1.5" strokeLinecap="round" />
          </svg>
          <span className="brand-name">睿文查新</span>
        </button>

        <div className="header-controls">
          <div className="style-switch" role="group" aria-label="界面风格">
            <button
              type="button"
              className={`style-pill ${uiStyle === 'apple' ? 'active' : ''}`}
              onClick={() => selectStyle('apple')}
            >
              Apple 液态玻璃
            </button>
            <button
              type="button"
              className={`style-pill ${uiStyle === 'google' ? 'active' : ''}`}
              onClick={() => selectStyle('google')}
            >
              Google 极简
            </button>
          </div>

          <div className="swatch-group" role="group" aria-label="主色调">
            <button
              type="button"
              className={`swatch-dot blue ${palette === 'default' ? 'active' : ''}`}
              aria-label="淡蓝色主题"
              title="淡蓝色主题"
              onClick={() => setPalette('default')}
            />
            {uiStyle === 'apple' && (
              <button
                type="button"
                className={`swatch-dot lilac ${palette === 'lilac' ? 'active' : ''}`}
                aria-label="淡紫色主题"
                title="淡紫色主题（Lilac Moon）"
                onClick={() => setPalette('lilac')}
              />
            )}
          </div>
        </div>
      </header>

      <main ref={main} tabIndex={-1} className="workspace">
        {(phase === 'landing' || phase === 'editing' || phase === 'submitting') && !resourceId && (
          <UploadView
            paper={paper}
            references={[]}
            onFiles={p => {
              setPaper(p);
              if (!submissionUncertain) setSubmitError(null);
            }}
            onSubmit={() => void submit()}
            busy={phase === 'submitting'}
            submitBlocked={submissionUncertain}
            error={submitError}
            recentRuns={recentRuns}
            onOpenRecent={taskId => setParams({ run: taskId })}
          />
        )}

        {(phase === 'queued' || phase === 'running') && (
          <ProgressView snapshot={snapshot} reconnecting={reconnecting} uiStyle={uiStyle} />
        )}

        {phase === 'succeeded' && (
          <section className="panel elevated" style={{ textAlign: 'center' }}>
            <div
              style={{
                width: 56,
                height: 56,
                borderRadius: '50%',
                margin: '0 auto 14px',
                display: 'grid',
                placeItems: 'center',
                background: 'var(--ok-bg)',
                color: 'var(--ok)',
              }}
              className={animateSuccess ? 'animate-success' : ''}
            >
              <Check size={28} />
            </div>
            <p className="orch-eyebrow">本次查新流程已结束</p>
            <h1 style={{ margin: '8px 0 10px' }}>{unfinished ? '部分核验未完成' : '查新完成'}</h1>
            {unfinished && (
              <p style={{ color: 'var(--ink-sub)', marginBottom: 20 }}>
                报告包含未完成的核验，请查看各查新点的原因与证据范围。
              </p>
            )}
            <div style={{ display: 'flex', gap: 10, justifyContent: 'center', marginTop: 20, flexWrap: 'wrap' }}>
              <button
                type="button"
                className="cta"
                onClick={() => setParams({ run: id!, view: 'report' })}
              >
                查看查新报告
                <ArrowRight size={16} />
              </button>
              <button type="button" className="chip-btn" onClick={restart}>
                开始新的查新
              </button>
            </div>
          </section>
        )}

        {phase === 'previewing' && snapshot && (
          <ReportView run={snapshot} onClose={() => setParams({ run: id! })} />
        )}

        {resourceId && <ResourceReportView id={resourceId} onClose={returnHome} />}

        {phase === 'failed' && (
          <section className="panel elevated" style={{ textAlign: 'center' }}>
            <p className="orch-eyebrow" style={{ color: 'var(--danger)' }}>
              本次查新未能完成
            </p>
            <h1 style={{ margin: '8px 0 10px' }}>{error?.status === 404 ? '任务已失效' : '暂时遇到问题'}</h1>
            <p role="alert" style={{ color: 'var(--ink-sub)' }}>
              {error?.message ?? (typeof snapshot?.error === 'string' ? snapshot.error : snapshot?.error?.message) ?? '查新运行失败。请检查文件后重新开始，或联系服务管理员。'}
            </p>
            <p style={{ fontFamily: 'var(--mono)', fontSize: 12, color: 'var(--ink-muted)' }}>任务编号 {id}</p>
            <div style={{ display: 'flex', gap: 10, justifyContent: 'center', marginTop: 20, flexWrap: 'wrap' }}>
              <button type="button" className="cta" onClick={restart}>
                重新开始
                <RotateCcw size={16} />
              </button>
              {error && error.status !== 404 && (
                <button type="button" className="chip-btn" onClick={retry}>
                  重新查询任务
                </button>
              )}
            </div>
          </section>
        )}
      </main>
    </div>
  );
}
