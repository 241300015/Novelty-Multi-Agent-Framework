import { useLayoutEffect, useRef, useState } from 'react';
import { Minus, Plus } from 'lucide-react';
import { Document, Page, pdfjs } from 'react-pdf';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';
pdfjs.GlobalWorkerOptions.workerSrc = workerUrl;
const options = { isEvalSupported: false };
export default function PdfReader({ file }: { file: File }) {
  const [pages, setPages] = useState(0);
  const [page, setPage] = useState(1);
  const [scale, setScale] = useState(1);
  const [baseWidth, setBaseWidth] = useState(0);
  const viewport = useRef<HTMLDivElement>(null);

  useLayoutEffect(() => {
    const element = viewport.current;
    if (!element) return;
    const fit = () => setBaseWidth(Math.min(800, element.clientWidth));
    fit();
    const observer = new ResizeObserver(fit);
    observer.observe(element);
    return () => observer.disconnect();
  }, []);

  return <div className="pdf-reader">
    <div className="pdf-controls" role="group" aria-label="PDF 阅读控制">
      <div className="pdf-pages">
        <button type="button" disabled={page <= 1} onClick={() => setPage(n => n - 1)}>上一页</button>
        <span role="status">{page} / {pages || '—'}</span>
        <button type="button" disabled={page >= pages} onClick={() => setPage(n => n + 1)}>下一页</button>
      </div>
      <div className="pdf-zoom">
        <button type="button" aria-label="缩小" disabled={!pages || scale <= .5} onClick={() => setScale(n => n - .25)}><Minus size={16}/></button>
        <span>{Math.round(scale * 100)}%</span>
        <button type="button" aria-label="放大" disabled={!pages || scale >= 2} onClick={() => setScale(n => n + .25)}><Plus size={16}/></button>
      </div>
    </div>
    <div className="pdf-stage"><div className="pdf-canvas" ref={viewport}>
      <Document file={file} options={options} onLoadSuccess={({numPages}) => setPages(numPages)}
        loading={<p role="status">正在加载 PDF…</p>}
        error={<p role="alert">PDF 无法预览，文件可能损坏或已加密。请检查文件。</p>}>
        {baseWidth > 0 && <Page pageNumber={page} width={baseWidth * scale} renderAnnotationLayer={false} renderTextLayer={false} loading={<p>正在绘制页面…</p>}/>}
      </Document>
    </div></div>
  </div>;
}
