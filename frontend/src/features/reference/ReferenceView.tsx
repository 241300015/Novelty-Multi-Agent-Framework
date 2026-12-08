import { BookOpen, FilePlus2, FileText } from 'lucide-react';
import { limits, size } from '../upload/validation';
import './reference.css';

type ReferenceMode = 'example' | 'guide';

const sections = {
  example: [
    { id: 'claims', title: '查新点与裁定' },
    { id: 'evidence', title: '对照材料' },
    { id: 'scope', title: '结论的适用范围' },
  ],
  guide: [
    { id: 'prepare', title: '准备论文' },
    { id: 'track', title: '跟踪任务' },
    { id: 'read', title: '阅读与保存报告' },
  ],
};

function SamplingDiagram() {
  return <figure className="ref-figure">
    <figcaption>采样方案示意</figcaption>
    <svg viewBox="0 0 380 126" role="img" aria-labelledby="ref-plot-title ref-plot-desc">
      <title id="ref-plot-title">根据相邻站点温差增设测点</title>
      <desc id="ref-plot-desc">城西测温 27 度，城中 31 度，城东 30 度。城西与城中相差 4 度，达到加密条件，在中点增设临时测点。</desc>
      <g fill="none" stroke="currentColor" strokeWidth="1" aria-hidden="true">
        <path d="M38 65H344" />
        <path d="M38 69V82 M191 69V82 M344 69V82" opacity=".35" />
        <path d="M38 38V33H191V38" strokeDasharray="2 3" />
        <path d="M114.5 70V101" strokeDasharray="2 3" />
      </g>
      <g aria-hidden="true">
        <circle cx="38" cy="65" r="5" /><circle cx="191" cy="65" r="5" /><circle cx="344" cy="65" r="5" />
        <circle cx="114.5" cy="65" r="11" className="ref-plot-halo" />
        <path d="M110 65h9m-4.5-4.5v9" stroke="currentColor" strokeWidth="1.5" />
        <g textAnchor="middle" className="ref-plot-text">
          <text x="114.5" y="23">温差 4 °C</text>
          <text x="38" y="99">城西 27°</text><text x="191" y="99">城中 31°</text><text x="344" y="99">城东 30°</text>
          <text x="114.5" y="121">增设测点</text>
        </g>
      </g>
    </svg>
  </figure>;
}

function ExampleReport() {
  return <>
    <section className="ref-section" aria-labelledby="claims">
      <h2 id="claims" tabIndex={-1}>查新点与裁定</h2>
      <div className="ref-finding">
        <div className="ref-finding-head"><h3>按站间温差加密采样</h3><span className="ref-verdict">不新颖</span></div>
        <p>论文提出，当相邻两站温差超过 2 °C 时，在两站中点增设临时测点。材料 A 已描述同样的触发条件与布点方式，覆盖了这项方法主张。</p>
      </div>
      <div className="ref-finding">
        <div className="ref-finding-head"><h3>相同预算下提高估温精度</h3><span className="ref-verdict ref-verdict-open">证据不足</span></div>
        <p>论文还主张，相同测点数下，加密方案能比均匀布点更准确地估计街区气温。材料 B 同时增加了测点数量，无法区分精度改善来自布点策略还是更多测点。</p>
      </div>
    </section>
    <section className="ref-section" aria-labelledby="evidence">
      <h2 id="evidence" tabIndex={-1}>对照材料</h2>
      <dl className="ref-evidence">
        <div><dt>材料 A</dt><dd><strong>采样规程摘录</strong><p>“相邻站温差超过 2 °C 时，先在连线中点布置一个临时测点，再复测该路段。”</p></dd></div>
        <div><dt>材料 B</dt><dd><strong>实验记录摘录</strong><p>“原有 12 个固定测点。增设 4 个临时测点后，留出街区的估温误差下降。”</p></dd></div>
      </dl>
    </section>
    <section className="ref-section" aria-labelledby="scope">
      <h2 id="scope" tabIndex={-1}>结论的适用范围</h2>
      <p>两项裁定仅限本例的虚构材料。要检验精度主张，还需要在相同街区、相同测点数量和同一组留出数据上，对比两种布点策略。</p>
    </section>
  </>;
}

function Guide() {
  return <>
    <section className="ref-section" aria-labelledby="prepare">
      <h2 id="prepare" tabIndex={-1}>准备论文</h2>
      <p>在工作台选择或拖入一篇 PDF。点击文件旁的预览按钮可检查正文，也可以删除并重新选择。点击“开始查新”后，文件才会上传。</p>
    </section>
    <section className="ref-section" aria-labelledby="track">
      <h2 id="track" tabIndex={-1}>跟踪任务</h2>
      <p>系统先解析论文、提取查新点，再为各项主张规划检索任务。检索并阅读相关文献后，系统核验证据并生成报告。需要补充检索时，进度页会显示当前轮次。</p>
      <p>保留任务页地址，稍后可从同一链接查看进度。遇到模型切换请求时，阅读原因，再选择允许切换或中断任务。</p>
    </section>
    <section className="ref-section" aria-labelledby="read">
      <h2 id="read" tabIndex={-1}>阅读与保存报告</h2>
      <p>任务结束后，选择“查看查新报告”。逐项阅读论文主张、对照文献和裁定理由，再检查检索范围、缺失材料及尚未完成的核验。</p>
      <p>“证据不足”表示当前材料无法支持裁定。若服务已生成报告文件，可在阅读页下载原件。</p>
    </section>
  </>;
}

export default function ReferenceView({ mode, onStart }: { mode: ReferenceMode; onStart: () => void }) {
  const example = mode === 'example';
  const Icon = example ? FileText : BookOpen;
  return <article className="ref-view" aria-labelledby="reference-title">
    <header className="ref-header">
      <div>
        <p className="ref-label"><Icon size={16} aria-hidden="true" />{example ? '示例报告' : '使用指南'}</p>
        <h1 id="reference-title">{example ? '城市热岛的自适应测温' : '如何开展论文查新'}</h1>
        <p className="ref-intro">{example ? '这份教学样例使用虚构的论文主张与对照材料，演示如何从证据读出裁定。' : '从提交一篇论文，到核对每项主张的证据与结论。'}</p>
      </div>
      {example ? <SamplingDiagram /> : <dl className="ref-spec">
        <div><dt>每次提交</dt><dd>1 篇论文</dd></div>
        <div><dt>文件格式</dt><dd>PDF</dd></div>
        <div><dt>最大文件</dt><dd>{size(Math.min(limits.fileBytes, limits.totalBytes))}</dd></div>
      </dl>}
    </header>
    <div className="ref-layout">
      <nav className="ref-toc" aria-label={example ? '示例报告目录' : '使用指南目录'}>
        <p className="ref-toc-title">本页目录</p>
        <ul>{sections[mode].map(section => <li key={section.id}><a href={'#' + section.id}>{section.title}</a></li>)}</ul>
      </nav>
      <div className="ref-body">
        {example ? <ExampleReport /> : <Guide />}
        <button className="primary ref-start" type="button" onClick={onStart}><FilePlus2 size={18} aria-hidden="true" />上传我的论文</button>
      </div>
    </div>
  </article>;
}
