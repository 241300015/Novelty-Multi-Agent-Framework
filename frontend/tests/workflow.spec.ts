import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
const snapshot = (status: string) => ({task_id:'test-run', status, created_at:'2026-09-16', updated_at:'2026-09-16', result:null, error:null});
const report = { available_formats:['md'], preview_url:'/api/novelty/runs/test-run/report?disposition=inline', downloads:{md:'/api/novelty/runs/test-run/report?disposition=attachment'} };

test('上传页仅显示论文上传框，并可返回首页', async ({page}) => {
  await page.goto('/'); await page.getByRole('button',{name:'开始查新',exact:true}).click();
  await expect(page.getByRole('button',{name:'选择论文 PDF'})).toBeVisible();
  await expect(page.getByText('上传参考文献')).toHaveCount(0);
  await page.getByRole('link',{name:'返回首页',exact:true}).click();
  await expect(page.getByRole('button',{name:'开始查新',exact:true})).toBeVisible();
});
test('上传 → 真实契约轮询 → 完成 → Markdown 预览与下载，并刷新恢复', async ({page}) => {
  let posts = 0; let polls = 0;
  await page.route('**/api/novelty/runs/files', async route => { posts++; expect(route.request().postDataBuffer()?.toString()).toContain('论文.pdf'); await route.fulfill({status:202,json:snapshot('queued')}); });
  await page.route('**/api/novelty/runs/test-run?view=reader', route => { polls++; return route.fulfill({json: polls < 2 ? snapshot('running') : {...snapshot('succeeded'), report}}); });
  await page.route('**/api/novelty/runs/test-run/report?*', route => route.fulfill({body:'# 查新报告\n\n证据不足，无法裁定。\n\n| 查新点 | 状态 |\n|---|---|\n| A | 待核验 |', headers:{'content-type':'text/markdown; charset=utf-8','content-disposition':"inline; filename*=UTF-8''%E6%9F%A5%E6%96%B0.md"}}));
  await page.goto('/'); await page.getByRole('button',{name:'开始查新',exact:true}).click();
  await page.getByLabel('论文文件', {exact:true}).setInputFiles({name:'论文.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4 test')});
  await page.getByRole('button',{name:'开始查新'}).click();
  await expect(page).toHaveURL(/run=test-run/); await expect(page.getByRole('heading',{name:'查新完成',exact:true})).toBeVisible(); expect(posts).toBe(1);
  await page.getByRole('button',{name:'查看查新报告'}).click(); await expect(page.getByRole('table')).toBeVisible();
  const download = page.waitForEvent('download'); await page.getByRole('button',{name:'下载',exact:true}).click(); expect((await download).suggestedFilename()).toBe('查新.md');
  await page.reload(); await expect(page.getByRole('table')).toBeVisible(); expect(posts).toBe(1);
  expect((await new AxeBuilder({page}).analyze()).violations).toEqual([]);
});
for (const status of [404,422,500]) test(`任务查询 HTTP ${status}`,async ({page}) => {
  await page.route('**/api/novelty/runs/test-run?view=reader',route => route.fulfill({status,json:{detail:'secret key /private/path'}}));
  await page.goto('/?run=test-run');
  await expect(page.getByText(status===404 ? '任务已失效' : status===422 ? '暂时遇到问题' : '连接中断，正在重连',{exact:true})).toBeVisible();
  await expect(page.getByText('secret key',{exact:false})).toHaveCount(0);
});
test('断网重连不会把任务变成失败',async ({page}) => {
  let offline=true; await page.route('**/api/novelty/runs/test-run?view=reader',route => offline ? route.abort() : route.fulfill({json:snapshot('running')}));
  await page.goto('/?run=test-run'); await expect(page.getByText('连接中断，正在重连')).toBeVisible(); offline=false; await expect(page.getByRole('heading',{name:'正在查新',exact:true})).toBeVisible({timeout:10000});
});
test('报告加载失败可重试且保留任务',async ({page}) => {
  await page.route('**/api/novelty/runs/test-run?view=reader',route => route.fulfill({json:{...snapshot('succeeded'),report}}));
  await page.route('**/api/novelty/runs/test-run/report?*',route => route.fulfill({status:500}));
  await page.goto('/?run=test-run&view=report'); await expect(page.getByRole('button',{name:'重新加载报告'})).toBeVisible();
  await page.getByRole('button',{name:'返回',exact:true}).click(); await expect(page.getByRole('heading',{name:'查新完成',exact:true})).toBeVisible();
});
for (const width of [390,768,1440]) test(`布局、月面版画与无障碍 ${width}`, async ({page}) => {
  await page.setViewportSize({width,height:900}); await page.emulateMedia({reducedMotion:'reduce'}); await page.goto('/');
  await expect(page.getByRole('heading',{level:1,name:'XNovelty'})).toBeVisible(); await page.screenshot({path:`test-results/landing-${width}.png`});
  await expect(page.getByRole('navigation')).toHaveCount(0);
  const art = page.getByRole('group', { name: '互动封面' });
  expect(await art.evaluate(el => el.clientWidth === innerWidth && el.clientHeight === innerHeight)).toBe(true);
  await art.focus(); await page.keyboard.press('Space');
  await expect(art).toHaveAttribute('data-paused', 'false');
  await page.keyboard.down('ArrowUp'); await expect(art).toHaveAttribute('data-tension', 'true'); await page.keyboard.up('ArrowUp');
  expect((await new AxeBuilder({page}).analyze()).violations).toEqual([]);
  await page.getByRole('button',{name:'开始查新',exact:true}).click(); await page.getByRole('button',{name:'开始查新'}).click(); await expect(page.getByRole('button',{name:'选择论文 PDF'})).toBeFocused();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy();
  expect((await new AxeBuilder({page}).analyze()).violations).toEqual([]); await page.screenshot({path:`test-results/upload-${width}.png`,fullPage:true});
});

test('手机封面可以拨弦、轻点暂停，再进入工作台', async ({browser}) => {
  const page = await browser.newPage({viewport: {width: 390, height: 844}, hasTouch: true, isMobile: true, reducedMotion: 'no-preference'});
  await page.goto('/');
  const cover = page.getByRole('group', { name: '互动封面' });
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Input.dispatchTouchEvent', { type:'touchStart', touchPoints:[{x:190,y:380}] });
  await cdp.send('Input.dispatchTouchEvent', { type:'touchMove', touchPoints:[{x:220,y:435}] });
  await expect(cover).toHaveAttribute('data-tension','true');
  await cdp.send('Input.dispatchTouchEvent', { type:'touchEnd', touchPoints:[] });
  await expect(cover).toHaveAttribute('data-paused','false');
  await page.touchscreen.tap(180, 380);
  await expect(cover).toHaveAttribute('data-paused','true');
  await page.getByRole('button',{name:'开始查新'}).tap();
  await expect(page.getByRole('button',{name:'选择论文 PDF'})).toBeVisible();
  await page.close();
});

test('简版直接请求 JSON，按文献号展开比较，仅在下载时读取 Markdown', async ({page}) => {
  const conciseUrl = '/api/novelty/runs/test-run/report/concise';
  const projection = {
    schema_version: 1, title:'动态图检索 | 跨域实验', title_en:null, compiled_on:'2026-12-01',
    purpose:'检索公开文献并逐项比较。', technical_summary:'模型按时间更新表示。', scope:'限定于已取得材料。',
    points:[{number:1, claim:'在动态图上增量更新', review_status:'reviewed', incomplete_reason:null, verdict:'partially_novel', verdict_label:'部分新颖',
      summary:'静态更新已被覆盖。', verdict_reason:'既有文献只比较了静态输入。', evidence_note:null,
      comparisons:[{reference_number:1, unlinked_work_id:null, adoption_note:null, identity_note:null, contributions:['分析图结构。'],
        material_reviews:[], material_note:null, relevance:[], features:[{feature:'时间窗口', reported_relation:'unknown', evidence_refs_verified:false, assessment:'摘要未报告窗口宽度。'}], scope_note:'仅取得摘要。'}]}],
    references:[{number:1, title:'既有图学习研究', links:['https://example.org/paper','javascript:alert(1)'], contributions:['分析图结构。']}],
    search:{sources:['arXiv'], terms:['动态图'], planned_queries:['"graph" AND "time"'], metadata_sources:['Crossref'], metadata_note:'用于核验题录。'},
    comparison_scope:'结论限于已评审的材料。', limitations:['缺少非英语文献。'], generation_note:'本报告由大语言模型生成。',
  };
  await page.route('**/api/novelty/runs/test-run?view=reader', route =>
    route.fulfill({json:{...snapshot('succeeded'),report:{...report,concise_url:conciseUrl}}}));
  let validResponse = false, downloads = 0, previews = 0;
  await page.route('**' + conciseUrl, route =>
    route.fulfill({json:validResponse ? projection : {schema_version:0}}));
  await page.route('**/report?disposition=inline', route => { previews++; return route.abort(); });
  await page.route('**/report?disposition=attachment', route => {
    downloads++; return route.fulfill({body:'# 图学习',headers:{'content-type':'text/markdown','content-disposition':'attachment; filename="concise.md"'}});
  });
  await page.setViewportSize({width:390,height:844});
  await page.goto('/?run=test-run&view=report');
  await expect(page.getByRole('alert')).toContainText('简版报告的数据格式不兼容');
  validResponse = true;
  await page.getByRole('button',{name:'重新加载报告'}).click();
  await expect(page.getByRole('heading',{name:projection.title})).toBeVisible();
  await page.getByText('逐篇比较（1）').click();
  await expect(page.getByText('摘要未报告窗口宽度。')).toBeVisible();
  await page.getByRole('link',{name:'[1] 既有图学习研究'}).click();
  await expect(page).toHaveURL(/#report-ref-1$/);
  await page.getByText('项目要点与检索策略').click();
  await expect(page.getByText('"graph" AND "time"')).toBeVisible();
  await expect(page.locator('a[href^="javascript:"]')).toHaveCount(0);
  expect((await new AxeBuilder({page}).analyze()).violations).toEqual([]);
  expect(previews).toBe(0); expect(downloads).toBe(0);
  const downloaded = page.waitForEvent('download');
  await page.getByRole('button',{name:'下载',exact:true}).click();
  expect((await downloaded).suggestedFilename()).toBe('concise.md');
  expect(downloads).toBe(1);
});
test('提交 422 后保留文件，允许修改重试', async ({page}) => {
  await page.route('**/api/novelty/runs/files', route => route.fulfill({status:422,json:{detail:'/private/secret'}}));
  await page.goto('/'); await page.getByRole('button',{name:'开始查新',exact:true}).click();
  await page.getByLabel('论文文件',{exact:true}).setInputFiles({name:'论文.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF')});
  await page.getByRole('button',{name:'开始查新'}).click(); await expect(page.getByText('文件或请求未通过校验，请检查后重新提交。')).toBeVisible(); await expect(page.getByRole('button',{name:'删除 论文.pdf'})).toBeEnabled();
});
test('提交响应丢失时阻止同一页面再次创建任务', async ({page}) => {
  let posts = 0;
  await page.route('**/api/novelty/runs/files', route => { posts++; return route.abort(); });
  await page.goto('/'); await page.getByRole('button',{name:'开始查新',exact:true}).click();
  await page.getByLabel('论文文件',{exact:true}).setInputFiles({name:'论文.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4')});
  await page.getByRole('button',{name:'开始查新'}).click();
  await expect(page.getByRole('button',{name:'提交状态待确认'})).toBeDisabled();
  expect(posts).toBe(1);
});
test('服务端阶段驱动进度，失败异常不暴露原文', async ({page}) => {
  let failed = false;
  await page.route('**/api/novelty/runs/test-run?view=reader', route => route.fulfill({json:failed ? {...snapshot('failed'),error:'API_KEY=secret'} : {...snapshot('running'),progress:{stage:'validate_evidence',round:2}}}));
  await page.goto('/?run=test-run'); await expect(page.getByText('第 5 / 6 阶段 · 正在补充检索 · 第 2 轮')).toBeVisible();
  failed=true; await expect(page.getByRole('heading',{name:'暂时遇到问题'})).toBeVisible(); await expect(page.getByText('API_KEY=secret')).toHaveCount(0);
});
test('补查回环展示后台实际研究阶段与轮次', async ({page}) => {
  await page.route('**/api/novelty/runs/test-run?view=reader', route => route.fulfill({json:{
    ...snapshot('running'), progress:{stage:'research',round:2},
  }}));
  await page.goto('/?run=test-run');
  await expect(page.getByText('第 4 / 6 阶段 · 正在补充检索 · 第 2 轮')).toBeVisible();
});
test('原有结构化结果可预览，不显示不存在的下载',async ({page}) => {
  await page.route('**/api/novelty/runs/test-run?view=reader',route=>route.fulfill({json:{...snapshot('succeeded'),result:{report:{paper_id:'P-001',conclusions:[{novelty_point_id:'NP-1',review_status:'insufficient_evidence',summary:'证据不足，无法裁定。'}],limitations:['检索范围有限']}}}}));
  await page.goto('/?run=test-run&view=report'); await expect(page.getByText('检索范围有限')).toBeVisible(); await expect(page.getByRole('button',{name:'下载',exact:true})).toHaveCount(0);
});
function smallPdf() {
  const objects = ['<< /Type /Catalog /Pages 2 0 R >>','<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 >>','<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 400] /Resources << >> >>','<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 400] /Resources << >> >>'];
  let pdf='%PDF-1.4\n'; const offsets=[0]; objects.forEach((obj,i)=>{offsets.push(pdf.length);pdf+=`${i+1} 0 obj\n${obj}\nendobj\n`;});
  const start=pdf.length;pdf+=`xref\n0 5\n0000000000 65535 f \n${offsets.slice(1).map(n=>String(n).padStart(10,'0')+' 00000 n \n').join('')}trailer\n<< /Size 5 /Root 1 0 R >>\nstartxref\n${start}\n%%EOF`;return Buffer.from(pdf);
}
test('PDF 本地预览、翻页、缩放、返回保留文件，无运行异常',async ({page}) => {
  const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));
  await page.goto('/');await page.getByRole('button',{name:'开始查新',exact:true}).click();
  await page.getByLabel('论文文件',{exact:true}).setInputFiles({name:'论文.pdf',mimeType:'application/pdf',buffer:smallPdf()});
  await page.getByRole('button',{name:'预览 论文.pdf'}).click();await expect(page.locator('canvas')).toBeVisible();await expect(page.getByText('1 / 2',{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'下一页'}).click();await expect(page.getByText('2 / 2',{exact:true})).toBeVisible();await page.getByRole('button',{name:'放大',exact:true}).click();await expect(page.getByText('125%',{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'返回',exact:true}).click();await expect(page.getByRole('button',{name:'预览 论文.pdf'})).toBeVisible();expect(errors).toEqual([]);
});

test('阅读示例保留本地论文，提交期间打开指南后可续看任务', async ({ page }) => {
  let creates = 0;
  let allowResponse!: () => void;
  const waitingForGuide = new Promise<void>(resolve => { allowResponse = resolve; });
  await page.route('**/api/novelty/runs/files', async route => {
    creates++;
    await waitingForGuide;
    await route.fulfill({ status: 202, json: snapshot('queued') });
  });
  await page.route('**/api/novelty/runs/test-run?view=reader', route => route.fulfill({ json: snapshot('running') }));
  await page.goto('/?page=workspace');
  await page.getByLabel('论文文件', { exact: true }).setInputFiles({
    name: '论文.pdf', mimeType: 'application/pdf', buffer: Buffer.from('%PDF-1.4'),
  });
  await page.getByRole('link', { name: '示例报告', exact: true }).click();
  await expect(page.getByText(/这份教学样例使用虚构的论文主张/)).toBeVisible();
  expect(creates).toBe(0);
  const workspace = page.getByRole('link', { name: '查新工作台' });
  await workspace.click();
  await expect(page.getByRole('button', { name: '预览 论文.pdf' })).toBeVisible();
  await page.getByRole('button', { name: '开始查新' }).click();
  await expect(page.getByRole('button', { name: '正在提交…' })).toBeDisabled();
  await page.getByRole('link', { name: '使用指南' }).click();
  allowResponse();
  await expect(workspace).toHaveAttribute('href', /run=test-run$/);
  await expect(page.getByRole('heading', { name: '如何开展论文查新' })).toBeVisible();
  await workspace.click();
  await expect(page.getByRole('heading', { name: '正在查新', exact: true })).toBeVisible();
  expect(creates).toBe(1);
});

test('支持简版与完整报告双视图切换及各自下载，并无障碍合规', async ({ page }) => {
  const conciseUrl = '/api/novelty/runs/test-run/report/concise';
  const fullPreviewUrl = '/api/novelty/runs/test-run/report?variant=full&disposition=inline';
  const fullDownloadUrl = '/api/novelty/runs/test-run/report?variant=full&disposition=attachment';
  const projection = {
    schema_version: 1, title: '双视图切换测试论文', title_en: null, compiled_on: '2026-12-09',
    purpose: '测试双视图。', technical_summary: '摘要。', scope: '公开文献。',
    points: [
      { number: 1, claim: '主张一：动态门控', review_status: 'reviewed', incomplete_reason: null, verdict: 'novel', verdict_label: '具备新颖性', summary: '新颖。', verdict_reason: null, evidence_note: null, comparisons: [] },
      { number: 2, claim: '主张二：稀疏正则', review_status: 'reviewed', incomplete_reason: null, verdict: 'partially_novel', verdict_label: '部分新颖', summary: '部分新颖。', verdict_reason: null, evidence_note: null, comparisons: [] },
    ],
    references: [],
    search: { sources: ['arXiv'], terms: ['gate'], planned_queries: [], metadata_sources: [], metadata_note: '' },
    comparison_scope: '范围。', limitations: [], generation_note: '自动生成。',
  };
  let fullPreviewHits = 0;
  await page.route('**/api/novelty/runs/test-run?view=reader', route =>
    route.fulfill({ json: { ...snapshot('succeeded'), report: { ...report, concise_url: conciseUrl, full_preview_url: fullPreviewUrl, full_download_url: fullDownloadUrl } } }));
  await page.route('**' + conciseUrl, route => route.fulfill({ json: projection }));
  await page.route('**/api/novelty/runs/test-run/report?variant=full&disposition=inline', route => {
    fullPreviewHits++;
    return route.fulfill({
      body: '# 完整查新报告\n\n完整证据链与详细对照段落。',
      headers: { 'content-type': 'text/markdown; charset=utf-8', 'content-disposition': 'inline; filename="full-report.md"' },
    });
  });
  await page.route('**/api/novelty/runs/test-run/report?variant=full&disposition=attachment', route =>
    route.fulfill({
      body: '# 完整查新报告\n\n完整证据链与详细对照段落。',
      headers: { 'content-type': 'text/markdown; charset=utf-8', 'content-disposition': 'attachment; filename="full-report.md"' },
    }));

  await page.goto('/?run=test-run&view=report');
  await expect(page.getByRole('heading', { name: '双视图切换测试论文' })).toBeVisible();
  expect(fullPreviewHits).toBe(0);

  await page.getByRole('button', { name: '新颖 (1)', exact: true }).click();
  await expect(page.getByText('主张一：动态门控')).toBeVisible();
  await expect(page.getByText('主张二：稀疏正则')).toHaveCount(0);

  await page.getByRole('button', { name: '完整报告' }).click();
  await expect(page.getByText('完整证据链与详细对照段落。')).toBeVisible();
  expect(fullPreviewHits).toBe(1);

  const dl = page.waitForEvent('download');
  await page.getByRole('button', { name: '下载', exact: true }).click();
  expect((await dl).suggestedFilename()).toBe('full-report.md');
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
});

test('工作台检测降级健康态，并自动清理 404 的最近任务记录', async ({ page }) => {
  await page.addInitScript(() => {
    window.localStorage.setItem('novelty.recent_runs.v1', JSON.stringify([
      { task_id: 'expired-run-1', filename: '旧论文.pdf', created_at: '2026-12-08T00:00:00Z' },
    ]));
  });
  await page.route('**/api/novelty/health', route =>
    route.fulfill({ json: { status: 'degraded', application: 'XNovelty', workflow: 'unavailable' } }));
  await page.route('**/api/novelty/runs/expired-run-1?view=reader', route =>
    route.fulfill({ status: 404, json: { detail: '查新任务不存在' } }));

  await page.goto('/?page=workspace');
  await expect(page.getByText(/后端查新工作流当前未就绪/)).toBeVisible();
  await expect(page.getByRole('link', { name: '研究首页' })).toHaveCount(0);
  await page.getByRole('button', { name: /^旧论文\.pdf/ }).click();
  await expect(page.getByRole('heading', { name: '任务已失效' })).toBeVisible();
  await page.getByRole('link', { name: '查新工作台' }).click();
  await expect(page.getByRole('button', { name: '选择论文 PDF' })).toBeVisible();
  await expect(page.getByText('旧论文.pdf')).toHaveCount(0);
});

test('从历史任务详情可一键返回工作台，且首页保持统一入口形态', async ({ page }) => {
  await page.addInitScript(() => {
    window.localStorage.setItem('novelty.recent_runs.v1', JSON.stringify([
      { task_id: 'test-run', filename: '已完成论文.pdf', created_at: '2026-12-09T00:00:00Z' },
    ]));
  });
  await page.route('**/api/novelty/runs/test-run?view=reader', route =>
    route.fulfill({ json: { ...snapshot('succeeded'), report } }));
  await page.route('**/api/novelty/runs/test-run/report?*', route =>
    route.fulfill({ body: '# 报告内容', headers: { 'content-type': 'text/markdown; charset=utf-8', 'content-disposition': 'inline; filename="r.md"' } }));

  await page.goto('/?page=workspace');
  await page.getByRole('button', { name: /^已完成论文\.pdf/ }).click();
  await expect(page.getByRole('heading', { name: '查新完成', exact: true })).toBeVisible();
  await page.getByRole('button', { name: '返回工作台', exact: true }).click();
  await expect(page.getByRole('button', { name: '选择论文 PDF' })).toBeVisible();

  await page.getByRole('button', { name: /^已完成论文\.pdf/ }).click();
  await page.getByRole('button', { name: '查看查新报告' }).click();
  await expect(page.getByRole('heading', { name: 'r.md' })).toBeVisible();

  await page.getByRole('link', { name: '查新工作台' }).click();
  await expect(page.getByRole('button', { name: '选择论文 PDF' })).toBeVisible();

  await page.getByRole('button', { name: /^已完成论文\.pdf/ }).click();
  await page.getByRole('link', { name: '返回首页', exact: true }).click();
  await expect(page.getByRole('button', { name: '开始查新', exact: true })).toBeVisible();
  await expect(page.getByRole('link', { name: '返回任务' })).toHaveCount(0);
});

test('独立恢复报告资源可只读预览、展示来源说明并无障碍合规', async ({ page }) => {
  const resourceId = 'rec-demo-001';
  await page.route(`**/api/novelty/report-artifacts/${resourceId}`, route => route.fulfill({
    json: {
      report_resource_id: resourceId,
      source_run_id: 'run-orig-001',
      source_runtime_id: 'rt-001',
      source_run_status: 'failed',
      live_recovery_id: 'live-rec-001',
      assembly_id: 'asm-001',
      report_kind: 'recovery_markdown',
      paper_id: 'paper-rec-01',
      upstream_recomputed: false,
      artifact_integrity: 'passed',
      semantic_status: 'inherited',
      source_issues: [{ point_id: 'NP-1', review_status: 'insufficient_evidence', incomplete_reason: 'technical_error' }],
      files: {
        'report.md': { sha256: 'abc123', bytes: 64, mime: 'text/markdown' },
        'provenance.json': { sha256: 'def456', bytes: 32, mime: 'application/json' },
      },
    },
  }));
  await page.route(`**/api/novelty/report-artifacts/${resourceId}/content`, route => route.fulfill({
    body: '# 恢复查新报告\n\n基于既有证据重组。',
    headers: { 'content-type': 'text/markdown; charset=utf-8', 'content-disposition': `inline; filename="recovery-report-${resourceId}.md"` },
  }));

  await page.goto(`/?report_resource_id=${resourceId}`);
  await expect(page.getByRole('heading', { name: '历史运行的恢复报告' })).toBeVisible();
  await expect(page.getByText('资源完整性：passed', { exact: false })).toBeVisible();
  await expect(page.getByText('NP-1：insufficient_evidence，未完成原因 technical_error')).toBeVisible();
  await expect(page.getByRole('link', { name: '下载来源说明' })).toHaveAttribute('href', `/api/novelty/report-artifacts/${resourceId}/provenance`);
  await expect(page.getByText('基于既有证据重组。')).toBeVisible();
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
});
