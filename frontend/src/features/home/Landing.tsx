import { Link } from 'react-router-dom';
import { ArrowUpRight } from 'lucide-react';
import LunarWeave from '../cover/LunarWeave';
import './landing.css';

export function Landing({ onStart, workspaceLink }: { onStart: () => void; workspaceLink: string }) {
  return (
    <section className="cover" aria-labelledby="cover-title">
      <LunarWeave />
      <div className="cover-imprint">
        <h1 id="cover-title" lang="en"><i>X</i>Novelty</h1>
        <div className="cover-entries">
          {new URLSearchParams(workspaceLink.slice(1)).has('run') &&
            <Link to={workspaceLink} className="cover-resume">返回任务</Link>}
          <button type="button" className="cover-enter" onClick={onStart}>开始查新<ArrowUpRight aria-hidden="true" size={18} strokeWidth={1.5}/></button>
        </div>
      </div>
    </section>
  );
}
