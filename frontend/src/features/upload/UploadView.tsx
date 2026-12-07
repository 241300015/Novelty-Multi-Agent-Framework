import { useRef, useState, type Ref } from 'react';
import { ArrowRight, Eye, FileText, Upload, X } from 'lucide-react';
import { accepts, limits, size, validateFiles } from './validation';
import { FilePreview } from '../report/FilePreview';
import type { RecentRunItem } from './recentRuns';

interface Props {
  paper: File | null;
  references: File[];
  onFiles: (paper: File | null, references: File[]) => void;
  onSubmit: () => void;
  busy: boolean;
  submitBlocked?: boolean;
  error: string | null;
  recentRuns?: RecentRunItem[];
  onOpenRecent?: (taskId: string) => void;
}

export function UploadView({
  paper,
  references,
  onFiles,
  onSubmit,
  busy,
  submitBlocked = false,
  error,
  recentRuns = [],
  onOpenRecent,
}: Props) {
  const [validation, setValidation] = useState<{ kind: 'paper' | 'references'; text: string } | null>(null);
  const [preview, setPreview] = useState<File | null>(null);
  const paperButton = useRef<HTMLButtonElement>(null);

  const select = (incoming: File[], kind: 'paper' | 'references') => {
    if (busy) return;
    const files = kind === 'paper' ? incoming : [...references, ...incoming];
    const issue = validateFiles(files, kind, kind === 'paper' ? references : paper ? [paper] : []);
    if (issue) {
      setValidation({ kind, text: issue });
      return;
    }
    setValidation(null);
    onFiles(kind === 'paper' ? files[0] : paper, kind === 'references' ? files : references);
  };

  const handleSubmit = () => {
    if (!paper) {
      setValidation({ kind: 'paper', text: '请先上传论文 PDF' });
      paperButton.current?.focus();
      return;
    }
    setValidation(null);
    onSubmit();
  };

  if (preview) {
    return <FilePreview file={preview} onClose={() => setPreview(null)} />;
  }

  return (
    <section className="upload-stage" aria-labelledby="upload-title" aria-busy={busy}>
      <h1 className="hero-title" id="upload-title">
        把论文放进来，
        <br />
        剩下的交给多智能体核验。
      </h1>
      <p className="hero-desc">
        自动拆解查新点、多路并行检索与跨源证据核验。支持本地 PDF 预览，单篇最大 {size(limits.fileBytes)}。
      </p>

      <div className="omni-capsule elevated">
        <Dropzone
          kind="paper"
          disabled={busy}
          onSelect={files => select(files, 'paper')}
          buttonRef={paperButton}
          invalid={validation?.kind === 'paper'}
          replacing={Boolean(paper)}
        />
        <button
          type="button"
          className="cta"
          onClick={handleSubmit}
          disabled={busy || submitBlocked}
        >
          {busy ? '正在提交…' : submitBlocked ? '提交状态待确认' : '开始查新'}
          <ArrowRight size={16} />
        </button>
      </div>

      {paper && (
        <div className="file-selected-bar elevated">
          <FileText size={18} />
          <div className="file-meta">
            <span className="file-name" title={paper.name}>
              {paper.name}
            </span>
            <small>
              {paper.name.split('.').pop()?.toUpperCase()} · {size(paper.size)} · {busy ? '上传中' : '待上传'}
            </small>
          </div>
          <button
            type="button"
            className="icon-btn"
            disabled={busy}
            onClick={() => setPreview(paper)}
            aria-label={`预览 ${paper.name}`}
          >
            <Eye size={16} />
          </button>
          <button
            type="button"
            className="icon-btn"
            disabled={busy}
            onClick={() => {
              setValidation(null);
              onFiles(null, references);
            }}
            aria-label={`删除 ${paper.name}`}
          >
            <X size={16} />
          </button>
        </div>
      )}

      {validation?.kind === 'paper' && (
        <p className="alert-text" id="paper-error" role="alert">
          {validation.text}
        </p>
      )}
      {import.meta.env.VITE_FILE_API_ENABLED === 'false' && (
        <p className="alert-text" style={{ color: 'var(--ink-sub)' }}>
          当前服务尚未开放文件查新。可选择并预览文件，暂不能提交。
        </p>
      )}
      {error && (
        <p className="alert-text" role="alert">
          {error}
        </p>
      )}

      {recentRuns.length > 0 && onOpenRecent && (
        <div className="recent-bar" aria-label="最近提交的任务">
          {recentRuns.map(item => (
            <button
              key={item.task_id}
              type="button"
              className="chip-btn"
              onClick={() => onOpenRecent(item.task_id)}
              title={`恢复任务 ${item.task_id}`}
            >
              最近：{item.filename}
            </button>
          ))}
        </div>
      )}
    </section>
  );
}

interface DropzoneProps {
  kind: 'paper' | 'references';
  disabled: boolean;
  onSelect: (files: File[]) => void;
  buttonRef?: Ref<HTMLButtonElement>;
  invalid: boolean;
  replacing: boolean;
}

function Dropzone({ kind, disabled, onSelect, buttonRef, invalid, replacing }: DropzoneProps) {
  const input = useRef<HTMLInputElement>(null);
  const [drag, setDrag] = useState(false);

  return (
    <>
      <input
        ref={input}
        type="file"
        hidden
        accept={accepts[kind]}
        multiple={kind === 'references'}
        disabled={disabled}
        aria-label={kind === 'paper' ? '论文文件' : '参考文献文件'}
        onChange={e => {
          if (e.target.files?.length) onSelect([...e.target.files]);
          e.target.value = '';
        }}
      />
      <button
        type="button"
        ref={buttonRef}
        className={`dropzone-btn ${drag ? 'dragging' : ''}`}
        disabled={disabled}
        aria-invalid={invalid}
        aria-describedby={`${kind}-error`}
        aria-label={kind === 'paper' ? '选择论文 PDF' : '选择参考文献'}
        onClick={() => input.current?.click()}
        onDragOver={e => {
          e.preventDefault();
          if (!disabled) setDrag(true);
        }}
        onDragLeave={() => setDrag(false)}
        onDrop={e => {
          e.preventDefault();
          setDrag(false);
          if (!disabled && e.dataTransfer.files.length) onSelect([...e.dataTransfer.files]);
        }}
      >
        <span className="upload-badge" aria-hidden="true">
          <Upload size={18} strokeWidth={1.75} />
        </span>
        <span>
          <strong className="drop-main">
            {replacing ? '点击选择新文件，替换当前论文' : '点击选择论文 PDF，或拖拽文件至此'}
          </strong>
          <span className="drop-sub">仅在点击“开始查新”后发送至服务端</span>
        </span>
      </button>
    </>
  );
}
