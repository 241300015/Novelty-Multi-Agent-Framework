import { useEffect, useRef, useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { BookMarked, Menu, X } from 'lucide-react';

export type Section = 'home' | 'workspace' | 'example' | 'guide';

interface Props {
  section: Section;
  workspaceLink: string;
  workspaceCurrent?: boolean;
}

export function SiteHeader({ section, workspaceLink, workspaceCurrent = section === 'workspace' }: Props) {
  const [expanded, setExpanded] = useState(false);
  const location = useLocation();
  const menuButton = useRef<HTMLButtonElement>(null);
  const header = useRef<HTMLElement>(null);

  useEffect(() => { setExpanded(false); }, [location.key]);
  useEffect(() => {
    if (!expanded) return;
    const dismiss = (event: PointerEvent) => {
      if (!header.current?.contains(event.target as Node)) setExpanded(false);
    };
    document.addEventListener('pointerdown', dismiss);
    return () => document.removeEventListener('pointerdown', dismiss);
  }, [expanded]);

  const links = [
    { key: 'workspace', label: '查新工作台', to: workspaceLink, current: workspaceCurrent },
    { key: 'example', label: '示例报告', to: '?page=example', current: section === 'example' },
  ];

  return <header className="site-header" ref={header} onKeyDown={e => {
    if (e.key === 'Escape' && expanded) {
      setExpanded(false);
      menuButton.current?.focus();
    }
  }}>
    <div className="masthead">
      <Link to="/" className="wordmark" aria-label="返回首页"><span className="brand-seal" aria-hidden="true"/><span lang="en">XNovelty</span></Link>
      <nav aria-label="主导航" id="primary-navigation" className={expanded ? 'top-nav is-open' : 'top-nav'}>
        {links.map(link => <Link key={link.key} to={link.to} aria-current={link.current ? 'page' : undefined} onClick={() => setExpanded(false)}>{link.label}</Link>)}
      </nav>
      <div className="header-tools">
        <Link className="guide-link" aria-current={section === 'guide' ? 'page' : undefined} to="?page=guide"><BookMarked size={16} strokeWidth={1.5} aria-hidden="true"/><span>使用指南</span></Link>
        <button className="menu-toggle" type="button" aria-label={expanded ? '关闭导航' : '打开导航'} aria-expanded={expanded} aria-controls="primary-navigation" onClick={() => setExpanded(!expanded)} ref={menuButton}>
          {expanded ? <X size={20}/> : <Menu size={20}/>}
        </button>
      </div>
    </div>
  </header>;
}

export function SiteFooter() {
  return <footer className="site-footer"><span className="footer-brand" lang="en"><span className="brand-seal" aria-hidden="true"/>XNovelty</span><span>多智能体论文查新系统</span></footer>;
}
