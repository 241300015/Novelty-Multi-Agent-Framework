import { useEffect, useRef, useState } from 'react';
import ReactMarkdown, { type Components } from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { ChevronDown, List } from 'lucide-react';

const components: Components = {
  a: ({ href, children }) => <a href={href} target="_blank" rel="noopener noreferrer">{children}</a>,
  img: ({ alt }) => <span>[图片：{alt || '未加载外部图片'}]</span>,
  h2: ({ children }) => <h2 tabIndex={-1}>{children}</h2>,
  table: ({ children }) => <div className="table-scroll"><table>{children}</table></div>,
};

export function Markdown({ text }: { text: string }) {
  const body = useRef<HTMLElement>(null);
  const [headings, setHeadings] = useState<HTMLHeadingElement[]>([]);
  useEffect(() => {
    const sections = body.current?.querySelectorAll<HTMLHeadingElement>('h2');
    setHeadings(sections ? Array.from(sections) : []);
  }, [text]);

  return <>
    {headings.length >= 3 && <nav className="report-navigation" aria-label="报告章节">
      <label>
        <List size={16} aria-hidden="true"/>
        <select aria-label="跳转章节" value="" onChange={event => {
          const heading = headings[Number(event.target.value)];
          heading?.focus({ preventScroll: true });
          heading?.scrollIntoView({ block: 'start' });
        }}>
          <option value="" disabled>跳转章节</option>
          {headings.map((heading, index) => <option key={index} value={index}>{heading.textContent}</option>)}
        </select>
        <ChevronDown size={14} aria-hidden="true"/>
      </label>
    </nav>}
    <article className="markdown" ref={body}>
      <ReactMarkdown remarkPlugins={[remarkGfm]} skipHtml components={components}>{text}</ReactMarkdown>
    </article>
  </>;
}
