import { ChevronLeft, Download } from 'lucide-react';

interface ReaderToolbarProps {
  title: string;
  detail?: string;
  onClose: () => void;
  onDownload?: () => void;
}

export function ReaderToolbar({ title, detail, onClose, onDownload }: ReaderToolbarProps) {
  return <header className="reader-toolbar">
    <button type="button" className="reader-action" onClick={onClose}>
      <ChevronLeft size={18} aria-hidden="true"/>返回
    </button>
    <div className="reader-identity">
      <h1>{title}</h1>
      {detail && <p>{detail}</p>}
    </div>
    {onDownload && <button type="button" className="reader-action reader-download" onClick={onDownload}>
      <Download size={17} aria-hidden="true"/>下载
    </button>}
  </header>;
}
