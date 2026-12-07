import { useEffect, useRef, useState } from 'react';
import { api, normalizeError, reportFile, saveFile } from '../../api/client';
import type { ConciseReport, RunSnapshot } from '../../api/contracts';
import { ConciseArticle } from './ConciseArticle';
import { FilePreview } from './FilePreview';
import { ReaderToolbar } from './ReaderToolbar';
function PublishedReport({ report, onClose }: { report: NonNullable<RunSnapshot['report']>; onClose: () => void }) {
  const [content, setContent] = useState<File | ConciseReport | null>(null);
  const [error, setError] = useState('');
  const [attempt, setAttempt] = useState(0);
  const [downloadError, setDownloadError] = useState('');
  const downloadRequest = useRef<AbortController | null>(null);
  const { concise_url, preview_url } = report;
  useEffect(() => {
    const controller = new AbortController();
    setError(''); setContent(null);
    const pending = concise_url ? api.getConciseReport(concise_url, controller.signal) : reportFile(preview_url, controller.signal);
    pending.then(value => { if (!controller.signal.aborted) setContent(value); })
      .catch(cause => { if (!controller.signal.aborted) setError(normalizeError(cause).message); });
    return () => controller.abort();
  }, [concise_url, preview_url, attempt]);
  useEffect(() => () => downloadRequest.current?.abort(), []);

  async function download() {
    if (!report.downloads.md || downloadRequest.current) return;
    const controller = new AbortController();
    downloadRequest.current = controller;
    setDownloadError('');
    try {
      const file = await reportFile(report.downloads.md, controller.signal);
      if (!controller.signal.aborted) saveFile(file);
    } catch (cause) {
      if (!controller.signal.aborted) setDownloadError(normalizeError(cause).message);
    } finally {
      downloadRequest.current = null;
    }
  }
  if (content instanceof File) return <FilePreview file={content} onClose={onClose}/>;
  return <section className="reader panel" aria-label="查新报告">
    <ReaderToolbar title="查新报告" onClose={onClose} onDownload={concise_url && report.downloads.md ? download : undefined}/>
    {downloadError && <p role="alert">下载失败。{downloadError}</p>}
    {content ? <ConciseArticle report={content}/> : error ? <div className="report-error">
      <p role="alert">{error}</p><button className="primary" onClick={() => setAttempt(n => n + 1)}>重新加载报告</button>
    </div> : <p role="status">正在加载报告…</p>}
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
