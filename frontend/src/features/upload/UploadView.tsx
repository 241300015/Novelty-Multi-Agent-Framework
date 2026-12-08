import { useRef, useState } from 'react';
import { Clock3, Eye, FileText, FileUp, ScanLine, X } from 'lucide-react';
import { FilePreview } from '../report/FilePreview';
import type { RecentRunItem } from './recentRuns';
import { accepts, limits, size, validateFiles } from './validation';

interface Props {
  paper: File | null;
  references: File[];
  onFiles: (paper: File | null, references: File[]) => void;
  onSubmit: () => void;
  busy: boolean;
  submitBlocked?: boolean;
  error: string | null;
  serviceDegraded?: boolean;
  recentRuns?: RecentRunItem[];
  onOpenRecent?: (taskId: string) => void;
  onRemoveRecent?: (taskId: string) => void;
}

export function UploadView({
  paper,
  references,
  onFiles,
  onSubmit,
  busy,
  submitBlocked = false,
  error,
  serviceDegraded = false,
  recentRuns = [],
  onOpenRecent,
  onRemoveRecent,
}: Props) {
  const [validation, setValidation] = useState<string | null>(null);
  const [preview, setPreview] = useState(false);
  const [dragging, setDragging] = useState(false);
  const input = useRef<HTMLInputElement>(null);
  const paperButton = useRef<HTMLButtonElement>(null);
  const serviceDisabled = import.meta.env.VITE_FILE_API_ENABLED === 'false';

  function select(files: File[]) {
    if (busy || !files.length) return;
    const issue = validateFiles(files, 'paper', references);
    setValidation(issue);
    if (!issue) onFiles(files[0], references);
  }

  function submit() {
    if (!paper) {
      setValidation('请先上传论文 PDF');
      paperButton.current?.focus();
      return;
    }
    setValidation(null);
    onSubmit();
  }

  if (preview && paper) return <FilePreview file={paper} onClose={() => setPreview(false)}/>;

  return (
    <section className="panel upload-view" aria-labelledby="upload-title" aria-busy={busy}>
      <div className="workspace-intro">
        <p className="workspace-kicker" lang="en">Manuscript intake</p>
        <h1 id="upload-title">新建查新</h1>
        <p className="workspace-lede">从论文原文中提取创新主张，检索相关文献，逐项核验支撑判断的证据。</p>
        <dl className="intake-spec">
          <div><dt>输入材料</dt><dd>单篇论文 PDF</dd></div>
          <div><dt>文件上限</dt><dd>{size(limits.fileBytes)}</dd></div>
          <div><dt>输出结果</dt><dd>查新报告</dd></div>
        </dl>
      </div>
      <div className="intake-form">
        <div className="field-label"><h2>上传论文原文</h2><span>必填</span></div>
        <input ref={input} type="file" hidden accept={accepts.paper} disabled={busy} aria-label="论文文件"
          onChange={event => {
            select(Array.from(event.currentTarget.files ?? []));
            event.currentTarget.value = '';
          }}/>
        <button ref={paperButton} className={dragging ? 'dropzone dragging' : 'dropzone'} type="button"
          disabled={busy} aria-label="选择论文 PDF" aria-invalid={!!validation}
          aria-describedby={validation ? 'paper-error' : 'paper-hint'}
          onClick={() => input.current?.click()}
          onDragOver={event => { event.preventDefault(); if (!busy) setDragging(true); }}
          onDragLeave={event => {
            if (!(event.relatedTarget instanceof Node) || !event.currentTarget.contains(event.relatedTarget)) setDragging(false);
          }}
          onDrop={event => { event.preventDefault(); setDragging(false); select(Array.from(event.dataTransfer.files)); }}>
          <span className="manuscript-icon" aria-hidden="true"><FileUp size={32} strokeWidth={1.4}/></span>
          <strong>{dragging ? '松开以选择文件' : paper ? '点击或拖入以替换论文' : '点击选择，或拖入论文'}</strong>
          <span className="drop-hint" id="paper-hint">PDF · 最大 {size(limits.fileBytes)}</span>
        </button>
        {paper && (
          <div className="selected-paper">
            <FileText aria-hidden="true" size={24} strokeWidth={1.5}/>
            <div className="file-meta"><strong title={paper.name}>{paper.name}</strong><small>{size(paper.size)} · {busy ? '上传中' : '待上传'}</small></div>
            <button type="button" className="file-action" disabled={busy} aria-label={`预览 ${paper.name}`} title="预览论文" onClick={() => setPreview(true)}><Eye size={19}/></button>
            <button type="button" className="file-action" disabled={busy} aria-label={`删除 ${paper.name}`} title="移除论文" onClick={() => { setValidation(null); onFiles(null, references); }}><X size={19}/></button>
          </div>
        )}
        {validation && <p className="field-error" id="paper-error" role="alert">{validation}</p>}
        {serviceDisabled && <p className="notice">当前服务尚未开放文件查新。可选择并预览文件，暂不能提交。</p>}
        {serviceDegraded && <p className="notice" role="status">后端查新工作流当前未就绪（degraded），请确认模型凭据或服务配置后再提交。</p>}
        {error && <p className="field-error" role="alert">{error}</p>}
        <div className="upload-footer">
          <p>点击“开始查新”后上传文件。</p>
          <button className="primary" type="button" onClick={submit} disabled={busy || submitBlocked || serviceDisabled}>
            <ScanLine size={17} aria-hidden="true"/>{busy ? '正在提交…' : submitBlocked ? '提交状态待确认' : '开始查新'}
          </button>
        </div>
        {recentRuns.length > 0 && onOpenRecent && (
          <div className="recent-runs" aria-label="最近提交的任务">
            <h3><Clock3 size={15} aria-hidden="true"/>最近提交记录</h3>
            <ul>
              {recentRuns.map(item => (
                <li key={item.task_id}>
                  <button type="button" className="recent-run-open" onClick={() => onOpenRecent(item.task_id)}>
                    <span className="recent-run-name" title={item.filename}>{item.filename}</span>
                    <span className="recent-run-id">{item.task_id.slice(0, 8)}</span>
                  </button>
                  {onRemoveRecent && (
                    <button
                      type="button"
                      className="recent-run-remove"
                      aria-label={`移除历史记录 ${item.filename}`}
                      onClick={() => onRemoveRecent(item.task_id)}
                    >
                      <X size={14} aria-hidden="true"/>
                    </button>
                  )}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </section>
  );
}
