import { useEffect, useState } from 'react';
import { ArrowLeft, Download } from 'lucide-react';
import { normalizeError, reportFile, saveFile } from '../../api/client';
import type { RunSnapshot } from '../../api/contracts';
import { FilePreview } from './FilePreview';

type Conclusion = NonNullable<RunSnapshot['result']>['report']['conclusions'][number];

function verdictLabel(c: Conclusion): { text: string; tone: 'novel' | 'partial' | 'not_novel' | 'incomplete' } {
  if (c.incomplete_reason === 'budget_exhausted') {
    return { text: '核验超时或预算耗尽，尚未完成', tone: 'incomplete' };
  }
  if (c.incomplete_reason && c.incomplete_reason !== 'semantic_evidence') {
    return { text: '核验未完成，无法裁定', tone: 'incomplete' };
  }
  if (c.review_status === 'insufficient_evidence') {
    return { text: '现有证据不足，无法裁定', tone: 'incomplete' };
  }
  if (c.verdict === 'novel') return { text: '新颖', tone: 'novel' };
  if (c.verdict === 'partially_novel') return { text: '部分新颖', tone: 'partial' };
  if (c.verdict === 'not_novel') return { text: '不新颖', tone: 'not_novel' };
  return { text: '未裁定', tone: 'incomplete' };
}

export function ReportView({ run, onClose }: { run: RunSnapshot; onClose: () => void }) {
  const structured = run.result?.report;
  const [selectedId, setSelectedId] = useState<string>(structured?.conclusions[0]?.novelty_point_id ?? '');
  const [filter, setFilter] = useState<'all' | 'novel' | 'partial' | 'not_novel' | 'incomplete'>('all');
  const [exporting, setExporting] = useState<'md' | 'pdf' | null>(null);
  const [exportError, setExportError] = useState('');
  const [fallbackFile, setFallbackFile] = useState<File | null>(null);
  const [fallbackError, setFallbackError] = useState('');

  useEffect(() => {
    if (structured?.conclusions.length) {
      setSelectedId(prev =>
        structured.conclusions.some(c => c.novelty_point_id === prev)
          ? prev
          : structured.conclusions[0].novelty_point_id
      );
    }
  }, [structured]);

  // 仅当后端未返回结构化 result.report 时，回退加载报告文件预览
  useEffect(() => {
    if (structured || !run.report) return;
    const controller = new AbortController();
    setFallbackError('');
    setFallbackFile(null);
    reportFile(run.report.preview_url, controller.signal)
      .then(value => {
        if (!controller.signal.aborted) setFallbackFile(value);
      })
      .catch(cause => {
        if (!controller.signal.aborted) setFallbackError(normalizeError(cause).message);
      });
    return () => controller.abort();
  }, [structured, run.report]);

  const handleDownload = async (format: 'md' | 'pdf') => {
    const url = run.report?.downloads[format] ?? (format === 'md' ? run.report?.preview_url : undefined);
    if (!url) return;
    setExporting(format);
    setExportError('');
    const controller = new AbortController();
    try {
      const file = await reportFile(url, controller.signal);
      saveFile(file);
    } catch (cause) {
      setExportError(normalizeError(cause).message);
    } finally {
      setExporting(null);
    }
  };

  if (!structured && fallbackFile) {
    return <FilePreview file={fallbackFile} onClose={onClose} />;
  }

  if (!structured) {
    return (
      <section className="panel elevated" aria-label="查新报告">
        <div className="reader-toolbar">
          <button type="button" className="chip-btn" onClick={onClose}>
            <ArrowLeft size={16} />
            返回
          </button>
          <h1>查新报告</h1>
        </div>
        {run.report ? (
          fallbackError ? (
            <p role="alert" className="alert-text">
              {fallbackError}
            </p>
          ) : (
            <p role="status">正在加载报告…</p>
          )
        ) : (
          <p role="alert">报告内容尚不可用，请返回后稍后重试。</p>
        )}
      </section>
    );
  }

  const conclusions = structured.conclusions.filter(c => {
    if (filter === 'all') return true;
    return verdictLabel(c).tone === filter;
  });
  const activeConclusion =
    conclusions.find(c => c.novelty_point_id === selectedId) ??
    conclusions[0] ??
    structured.conclusions[0];

  const metaSections: [string, string[]][] = [
    ['研究局限', structured.limitations],
    ['缺失参考文献', structured.missing_references],
    ['缺失基线', structured.missing_baselines],
    ['引用问题', structured.citation_issues],
  ];

  return (
    <section aria-label="查新报告">
      <div className="orch-head">
        <div>
          <span className="orch-eyebrow">PAPER · {structured.paper_id} · STRUCTURED REPORT</span>
          <h1>结构化查新核验结论</h1>
        </div>
        <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
          <button type="button" className="chip-btn" onClick={onClose}>
            <ArrowLeft size={15} />
            返回
          </button>
          {run.report?.downloads.md && (
            <button
              type="button"
              className="chip-btn"
              disabled={exporting !== null}
              onClick={() => void handleDownload('md')}
            >
              <Download size={15} />
              {exporting === 'md' ? '导出中…' : '导出 Markdown'}
            </button>
          )}
          {run.report?.downloads.pdf && (
            <button
              type="button"
              className="chip-btn"
              disabled={exporting !== null}
              onClick={() => void handleDownload('pdf')}
            >
              <Download size={15} />
              {exporting === 'pdf' ? '导出中…' : '导出 PDF'}
            </button>
          )}
        </div>
      </div>

      {exportError && (
        <p role="alert" className="alert-text" style={{ marginBottom: 14 }}>
          {exportError}
        </p>
      )}

      <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 18 }}>
        {(
          [
            ['all', `全部 (${structured.conclusions.length})`],
            ['novel', '新颖'],
            ['partial', '部分新颖'],
            ['not_novel', '不新颖'],
            ['incomplete', '未完成 / 证据不足'],
          ] as const
        ).map(([key, label]) => (
          <button
            key={key}
            type="button"
            className={`chip-btn ${filter === key ? 'cta' : ''}`}
            onClick={() => setFilter(key)}
          >
            {label}
          </button>
        ))}
      </div>

      <div className="report-split">
        <div>
          {conclusions.map(c => {
            const v = verdictLabel(c);
            const isActive = activeConclusion?.novelty_point_id === c.novelty_point_id;
            return (
              <button
                key={c.novelty_point_id}
                type="button"
                className={`claim-card ${isActive ? 'active' : ''}`}
                onClick={() => setSelectedId(c.novelty_point_id)}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                  <span style={{ fontFamily: 'var(--mono)', fontSize: 12, color: 'var(--ink-muted)' }}>
                    {c.novelty_point_id} · {v.text}
                  </span>
                  <span className={`badge ${v.tone}`}>{v.text}</span>
                </div>
                <p style={{ margin: 0, fontSize: 14, lineHeight: 1.6, color: 'var(--ink)' }}>{c.summary}</p>
              </button>
            );
          })}
        </div>

        {activeConclusion && (
          <aside className="inspector elevated">
            {(() => {
              const v = verdictLabel(activeConclusion);
              return (
                <>
                  <div className="orch-eyebrow" style={{ marginBottom: 8 }}>
                    {activeConclusion.novelty_point_id} · EVIDENCE INSPECTOR
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10, marginBottom: 14 }}>
                    <h2 style={{ margin: 0, fontSize: 18, fontWeight: 600 }}>{activeConclusion.novelty_point_id}</h2>
                    <span className={`badge ${v.tone}`}>{v.text}</span>
                  </div>
                  <div className="ev-item" style={{ marginTop: 0, marginBottom: 16 }}>
                    <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--ink-muted)', marginBottom: 6 }}>
                      核验摘要
                    </div>
                    <p style={{ margin: 0, fontSize: 14, lineHeight: 1.65 }}>{activeConclusion.summary}</p>
                  </div>
                  {activeConclusion.verdict_reason && (
                    <div className="ev-item" style={{ marginBottom: 16 }}>
                      <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--ink-muted)', marginBottom: 6 }}>
                        裁定理由
                      </div>
                      <p style={{ margin: 0, fontSize: 13.5, lineHeight: 1.65, color: 'var(--ink-sub)' }}>
                        {activeConclusion.verdict_reason}
                      </p>
                    </div>
                  )}
                </>
              );
            })()}

            {metaSections.map(([title, values]) => (
              <div key={title} className="ev-item">
                <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--ink-muted)', marginBottom: 4 }}>
                  {title}
                </div>
                {values.length ? (
                  <ul style={{ margin: 0, paddingLeft: 18, fontSize: 13, color: 'var(--ink-sub)', lineHeight: 1.6 }}>
                    {values.map((val, idx) => (
                      <li key={idx}>{val}</li>
                    ))}
                  </ul>
                ) : (
                  <p style={{ margin: 0, fontSize: 13, color: 'var(--ink-muted)' }}>无。</p>
                )}
              </div>
            ))}
          </aside>
        )}
      </div>
    </section>
  );
}
