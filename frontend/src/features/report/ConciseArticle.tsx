import { useState } from 'react';
import type { ConciseReport } from '../../api/contracts';
import './concise.css';

type Point = ConciseReport['points'][number];
type Comparison = Point['comparisons'][number];
type FilterKey = 'all' | 'novel' | 'partial' | 'not_novel' | 'incomplete';

function classifyPoint(point: Point): Exclude<FilterKey, 'all'> {
  if (point.incomplete_reason && point.incomplete_reason !== 'semantic_evidence') return 'incomplete';
  if (point.review_status === 'insufficient_evidence') return 'incomplete';
  if (point.verdict === 'novel') return 'novel';
  if (point.verdict === 'partially_novel') return 'partial';
  if (point.verdict === 'not_novel') return 'not_novel';
  return 'incomplete';
}

function ComparisonNotes({ work }: { work: Comparison }) {
  return <>
    {work.adoption_note && <p>{work.adoption_note}</p>}
    {work.identity_note && <p>{work.identity_note}</p>}
    {work.contributions.map((value, i) => <p key={i}>{value}</p>)}
    {work.material_reviews.map((value, i) => <p key={i}><strong>材料评审</strong>　{value}</p>)}
    {work.material_note && <p>{work.material_note}</p>}
    {work.relevance.map((value, i) => <p key={i}><strong>相关性</strong>　{value}</p>)}
    {work.features.length > 0 && <dl className="feature-list">
      {work.features.map((feature, i) => <div key={i}><dt>{feature.feature}</dt><dd>{feature.assessment}</dd></div>)}
    </dl>}
    {work.scope_note && <p className="comparison-scope">{work.scope_note}</p>}
  </>;
}

function SourceLink({ href }: { href: string }) {
  try {
    const url = new URL(href);
    if (url.protocol === 'https:' || url.protocol === 'http:') {
      return <a className="reference-source" href={url.href} target="_blank" rel="noreferrer">{url.hostname} ↗</a>;
    }
  } catch { /* A reference without a usable URL can still be cited by number. */ }
  return null;
}

export function ConciseArticle({ report }: { report: ConciseReport }) {
  const { search, references, points } = report;
  const [filter, setFilter] = useState<FilterKey>('all');
  const titles = new Map(references.map(ref => [ref.number, ref.title]));
  const counts: Record<FilterKey, number> = { all: points.length, novel: 0, partial: 0, not_novel: 0, incomplete: 0 };
  for (const point of points) counts[classifyPoint(point)] += 1;
  const visiblePoints = filter === 'all' ? points : points.filter(point => classifyPoint(point) === filter);
  const filterOptions: [FilterKey, string][] = [
    ['all', `全部 (${counts.all})`],
    ['novel', `新颖 (${counts.novel})`],
    ['partial', `部分新颖 (${counts.partial})`],
    ['not_novel', `不新颖 (${counts.not_novel})`],
    ['incomplete', `未完成 / 证据不足 (${counts.incomplete})`],
  ];
  return <article className="concise-article" aria-labelledby="concise-title">
    <header className="concise-heading">
      <p className="concise-date">编制于 <time dateTime={report.compiled_on}>{report.compiled_on}</time></p>
      <h2 id="concise-title">{report.title}</h2>
      {report.title_en && report.title_en !== report.title && <p className="concise-translation" lang="en">{report.title_en}</p>}
      <p className="concise-counts">{points.length} 项查新点<span aria-hidden="true">／</span>{references.length} 篇对照文献</p>
    </header>

    <section aria-labelledby="findings-title">
      <h3 id="findings-title">查新点与结论</h3>
      {points.length > 1 && <div className="concise-filters" role="group" aria-label="按查新结论筛选">
        {filterOptions.filter(([key]) => key === 'all' || counts[key] > 0).map(([key, label]) => (
          <button
            key={key}
            type="button"
            className={filter === key ? 'filter-pill active' : 'filter-pill'}
            aria-pressed={filter === key}
            onClick={() => setFilter(key)}
          >
            {label}
          </button>
        ))}
      </div>}
      {points.length === 0 && <p>未生成查新点。</p>}
      {points.length > 0 && visiblePoints.length === 0 && <p>当前筛选条件下暂无查新点。</p>}
      {visiblePoints.map(point => <section className="concise-finding" key={point.number}>
        <div className="finding-index"><span>查新点 {point.number}</span><span className="finding-verdict">{point.verdict_label}</span></div>
        <h4>{point.claim}</h4>
        {point.summary && <p>{point.summary}</p>}
        {point.verdict_reason && point.verdict_reason !== point.summary && <p><strong>裁定依据</strong>　{point.verdict_reason}</p>}
        {point.evidence_note && <p>{point.evidence_note}</p>}
        {point.comparisons.length > 0 && <details className="concise-disclosure">
          <summary>逐篇比较（{point.comparisons.length}）</summary>
          {point.comparisons.map((work, i) => <section className="work-comparison" key={i}>
            <h5>{work.reference_number !== null && titles.has(work.reference_number)
              ? <a href={'#report-ref-' + work.reference_number}>[{work.reference_number}] {titles.get(work.reference_number)}</a>
              : '未关联编号的文献' + (work.unlinked_work_id ? ' · ' + work.unlinked_work_id : '')}</h5>
            <ComparisonNotes work={work}/>
          </section>)}
        </details>}
      </section>)}
    </section>

    <section aria-labelledby="refs-title">
      <h3 id="refs-title">对照文献</h3>
      {references.length === 0 && <p>未取得可用于对比的有效文献证据，不能据此认定相关文献不存在。</p>}
      <ol className="concise-bibliography">{references.map(ref =>
        <li key={ref.number} id={'report-ref-' + ref.number} tabIndex={-1} value={ref.number}>
          <span className="ref-number" aria-hidden="true">[{ref.number}]</span>
          <div><h4>{ref.title}</h4>{ref.contributions.map((value, i) => <p key={i}>{value}</p>)}
            {ref.links.map(href => <SourceLink key={href} href={href}/>)}
          </div>
        </li>)}</ol>
    </section>

    <details className="concise-method">
      <summary>项目要点与检索策略</summary>
      <dl>
        <dt>查新目的</dt><dd>{report.purpose}</dd>
        <dt>科学技术要点</dt><dd>{report.technical_summary}</dd>
        <dt>查新范围</dt><dd>{report.scope}</dd>
        <dt>文献检索来源</dt><dd>{search.sources.join('、') || '未记录实际检索来源。'}</dd>
        <dt>检索词</dt><dd>{search.terms.join('、') || '未提供关键词。'}</dd>
        <dt>计划检索式</dt><dd>{search.planned_queries.length
          ? <ol>{search.planned_queries.map((query, i) => <li key={i}><code>{query}</code></li>)}</ol>
          : '未记录计划检索式。'}</dd>
        <dt>元数据核验来源</dt><dd>{search.metadata_sources.join('、') || '未记录实际使用的元数据核验来源。'}
          <p>{search.metadata_note}</p></dd>
      </dl>
    </details>
    <section aria-labelledby="scope-title">
      <h3 id="scope-title">结论范围与局限</h3>
      <p>{report.comparison_scope}</p>
      {report.limitations.length > 0 && <ul>{report.limitations.map((value, i) => <li key={i}>{value}</li>)}</ul>}
    </section>
    <p className="concise-colophon">{report.generation_note}</p>
  </article>;
}
