import type { ReactNode } from 'react';
import { ChevronLeft, Download } from 'lucide-react';

interface ReaderToolbarProps {
  title: string;
  detail?: string;
  onClose: () => void;
  onDownload?: () => void;
  downloadLabel?: string;
  actions?: ReactNode;
}

export function ReaderToolbar({ title, detail, onClose, onDownload, downloadLabel = '下载', actions }: ReaderToolbarProps) {
  return <header className="reader-toolbar">
    <button type="button" className="reader-action" onClick={onClose}>
      <ChevronLeft size={18} aria-hidden="true"/>返回
    </button>
    <div className="reader-identity">
      <h1>{title}</h1>
      {detail && <p>{detail}</p>}
    </div>
    <div className="reader-actions">
      {actions}
      {onDownload && <button type="button" className="reader-action reader-download" onClick={onDownload}>
        <Download size={17} aria-hidden="true"/>{downloadLabel}
      </button>}
    </div>
  </header>;
}
