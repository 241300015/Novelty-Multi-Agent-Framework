import { lazy, Suspense, useEffect, useRef, useState } from 'react';
import { api, normalizeError, reportFile, saveFile } from '../../api/client';
import type { ConciseReport, RunSnapshot } from '../../api/contracts';
import { ConciseArticle } from './ConciseArticle';
import { FilePreview } from './FilePreview';
import { ReaderToolbar } from './ReaderToolbar';

const Markdown = lazy(() => import('./Markdown').then(module => ({ default: module.Markdown })));

type ReportVariant = 'concise' | 'full';

function PublishedReport({ report, onClose }: { report: NonNullable<RunSnapshot['report']>; onClose: () => void }) {
  const hasConcise = Boolean(report.concise_url);
  const hasDual = Boolean(report.concise_url && report.full_preview_url);
  const [variant, setVariant] = useState<ReportVariant>(hasConcise ? 'concise' : 'full');
  const [concise, setConcise] = useState<ConciseReport | null>(null);
  const [conciseError, setConciseError] = useState('');
  const [fullFile, setFullFile] = useState<File | null>(null);
  const [fullText, setFullText] = useState<string | null>(null);
  const [fullError, setFullError] = useState('');
  const [attempt, setAttempt] = useState(0);
  const [downloadError, setDownloadError] = useState('');
  const downloadRequest = useRef<AbortController | null>(null);
  const { concise_url, preview_url, full_preview_url } = report;

  useEffect(() => {
    setVariant(concise_url ? 'concise' : 'full');
    setConcise(null); setConciseError('');
    setFullFile(null); setFullText(null); setFullError('');
  }, [concise_url, preview_url, full_preview_url]);

  useEffect(() => {
    if (variant !== 'concise' || !concise_url || concise) return;
    const controller = new AbortController();
    setConciseError('');
    api.getConciseReport(concise_url, controller.signal)
      .then(value => { if (!controller.signal.aborted) setConcise(value); })
      .catch(cause => { if (!controller.signal.aborted) setConciseError(normalizeError(cause).message); });
    return () => controller.abort();
  }, [variant, concise_url, concise, attempt]);

  useEffect(() => {
    const targetUrl = variant === 'full' ? (full_preview_url ?? preview_url) : null;
    if (!targetUrl || fullFile) return;
    const controller = new AbortController();
    setFullError('');
    reportFile(targetUrl, controller.signal)
      .then(async file => {
        if (controller.signal.aborted) return;
        const isMarkdown = /\.(md|markdown)$/i.test(file.name) || file.type === 'text/markdown';
        const text = isMarkdown ? await file.text() : null;
        if (!controller.signal.aborted) {
          setFullFile(file);
          setFullText(text);
        }
      })
      .catch(cause => { if (!controller.signal.aborted) setFullError(normalizeError(cause).message); });
    return () => controller.abort();
  }, [variant, full_preview_url, preview_url, fullFile, attempt]);

  useEffect(() => () => downloadRequest.current?.abort(), []);

  async function download(url: string | undefined) {
    if (!url || downloadRequest.current) return;
    const controller = new AbortController();
    downloadRequest.current = controller;
    setDownloadError('');
    try {
      const file = await reportFile(url, controller.signal);
      if (!controller.signal.aborted) saveFile(file);
    } catch (cause) {
      if (!controller.signal.aborted) setDownloadError(normalizeError(cause).message);
    } finally {
      downloadRequest.current = null;
    }
  }

  // Single non-concise report file keeps the standalone FilePreview experience (supports PDF / Markdown / TXT).
  if (!hasConcise && fullFile) return <FilePreview file={fullFile} onClose={onClose}/>;

  const activeDownloadUrl = variant === 'full'
    ? (report.full_download_url ?? report.downloads.md)
    : report.downloads.md;
  const pdfDownloadUrl = report.downloads.pdf;

  const toolbarActions = (hasDual || pdfDownloadUrl) ? <>
    {hasDual && <div className="report-variant-switch" role="group" aria-label="报告视图切换">
      <button
        type="button"
        className={variant === 'concise' ? 'variant-tab active' : 'variant-tab'}
        aria-pressed={variant === 'concise'}
        onClick={() => setVariant('concise')}
      >
        简版报告
      </button>
      <button
        type="button"
        className={variant === 'full' ? 'variant-tab active' : 'variant-tab'}
        aria-pressed={variant === 'full'}
        onClick={() => setVariant('full')}
      >
        完整报告
      </button>
    </div>}
    {pdfDownloadUrl && <button
      type="button"
      className="reader-action"
      onClick={() => void download(pdfDownloadUrl)}
    >
      下载 PDF
    </button>}
  </> : undefined;

  const activeError = variant === 'concise' ? conciseError : fullError;
  const retryLoad = () => {
    if (variant === 'concise') { setConcise(null); setConciseError(''); }
    else { setFullFile(null); setFullText(null); setFullError(''); }
    setAttempt(n => n + 1);
  };

  return <section className="reader panel" aria-label="查新报告">
    <ReaderToolbar
      title={variant === 'full' && hasDual ? '完整查新报告' : '查新报告'}
      detail={hasDual ? (variant === 'concise' ? '简版结构化视图' : '完整 Markdown 报告') : undefined}
      onClose={onClose}
      actions={toolbarActions}
      onDownload={activeDownloadUrl ? () => {
        if (variant === 'full' && fullFile && !report.full_download_url) saveFile(fullFile);
        else void download(activeDownloadUrl);
      } : undefined}
    />
    {downloadError && <p role="alert">下载失败。{downloadError}</p>}
    {variant === 'concise' ? (
      concise ? <ConciseArticle report={concise}/> : activeError ? <div className="report-error">
        <p role="alert">{activeError}</p><button className="primary" onClick={retryLoad}>重新加载报告</button>
      </div> : <p role="status">正在加载报告…</p>
    ) : (
      fullFile && fullText !== null ? (
        <Suspense fallback={<p className="reader-message" role="status">正在加载阅读器…</p>}>
          <Markdown text={fullText}/>
        </Suspense>
      ) : fullFile ? (
        <FilePreview file={fullFile} onClose={onClose}/>
      ) : activeError ? <div className="report-error">
        <p role="alert">{activeError}</p><button className="primary" onClick={retryLoad}>重新加载报告</button>
      </div> : <p role="status">正在加载完整报告…</p>
    )}
  </section>;
}

export function ReportView({ run, onClose }: { run: RunSnapshot; onClose: () => void }) {
  if (run.report) return <PublishedReport report={run.report} onClose={onClose}/>;
  const structured = run.result?.report;
  return <section className="reader panel" aria-label="查新报告">
    <ReaderToolbar title="查新报告" onClose={onClose}/>
    {structured ? <article className="structured-report">
      <p className="notice">当前展示结构化报告。服务尚未提供报告文件，暂不支持下载。</p>
      <h2>{structured.paper_id} · 查新报告</h2>
      {structured.conclusions.map((c, i) => <section key={i}><h3>{c.novelty_point_id} · {c.incomplete_reason === 'budget_exhausted' ? '核验超时或预算耗尽，尚未完成' : c.incomplete_reason && c.incomplete_reason !== 'semantic_evidence' ? '核验未完成，无法裁定' : c.review_status === 'insufficient_evidence' ? '现有证据不足，无法裁定' : ({ novel: '新颖', partially_novel: '部分新颖', not_novel: '不新颖' }[c.verdict ?? ''] ?? '未裁定')}</h3><p>{c.summary}</p>{c.verdict_reason && <p>裁定理由：{c.verdict_reason}</p>}</section>)}
      {([['研究局限', structured.limitations], ['缺失参考文献', structured.missing_references], ['缺失基线', structured.missing_baselines], ['引用问题', structured.citation_issues]] as [string, string[]][]).map(([title, values]) => <section key={title}><h3>{title}</h3>{values.length ? <ul>{values.map((v, i) => <li key={i}>{v}</li>)}</ul> : <p>无。</p>}</section>)}
    </article> : <p role="alert">报告内容尚不可用，请返回后稍后重试。</p>}
  </section>;
}
