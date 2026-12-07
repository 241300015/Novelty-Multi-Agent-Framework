import { lazy, Suspense, useEffect, useState } from 'react';
import { saveFile } from '../../api/client';
import { size } from '../upload/validation';

import { ReaderToolbar } from './ReaderToolbar';
const PdfReader = lazy(() => import('./PdfReader'));
const Markdown = lazy(() => import('./Markdown').then(module => ({ default: module.Markdown })));
export function FilePreview({ file, onClose }: { file: File; onClose: () => void }) {
  const [text, setText] = useState<string | null>(null);
  const [error, setError] = useState(false);
  const pdf = file.type === 'application/pdf' || /\.pdf$/i.test(file.name);
  const markdown = /\.(md|markdown)$/i.test(file.name) || file.type === 'text/markdown';
  const plain = file.type === 'text/plain' || /\.txt$/i.test(file.name);
  useEffect(() => {
    let active = true;
    setText(null);
    setError(false);
    if (!pdf && (markdown || plain)) {
      file.text()
        .then(value => { if (active) setText(value); })
        .catch(() => { if (active) setError(true); });
    }
    return () => { active = false; };
  }, [file, pdf, markdown, plain]);
  const format = pdf ? 'PDF' : markdown ? 'Markdown' : plain ? 'TXT' : '';
  const detail = [format, size(file.size)].filter(Boolean).join(' · ');
  return <section className="reader panel" aria-label="文件预览">
    <ReaderToolbar title={file.name} detail={detail} onClose={onClose} onDownload={() => saveFile(file)}/>
    {error ? <p className="reader-message" role="alert">文件读取失败，请关闭预览后重试。</p>
      : pdf ? <Suspense fallback={<p className="reader-message" role="status">正在加载阅读器…</p>}><PdfReader file={file}/></Suspense>
      : (markdown || plain) && text === null ? <p className="reader-message" role="status">正在读取文件…</p>
      : markdown ? <Suspense fallback={<p className="reader-message" role="status">正在加载阅读器…</p>}><Markdown text={text ?? ''}/></Suspense>
      : plain ? <pre className="plain-text">{text}</pre>
      : <p className="reader-message">暂不支持此格式的预览，可下载查看。</p>}
  </section>;
}
