import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { limits, validateFiles } from '../features/upload/validation';
import { ApiError, downloadFilename, normalizeError, runFailureMessage, safeApiUrl } from '../api/client';
import { conciseReportSchema, snapshotSchema, stageIndex } from '../api/contracts';
import { retryDelay } from '../features/run-progress/useRun';
import { ProgressView } from '../features/run-progress/ProgressView';
import { UploadView } from '../features/upload/UploadView';
import { loadRecentRuns, removeRecentRun, saveRecentRun } from '../features/upload/recentRuns';
import { ConciseArticle } from '../features/report/ConciseArticle';
import { Markdown } from '../features/report/Markdown';
import { ReportView } from '../features/report/ReportView';
const pdf = () => new File(['%PDF-1.4'], '论文.pdf', { type: 'application/pdf' });
describe('文件校验', () => {
  it('校验类型、空文件、数量、MIME 和大小', () => {
    expect(validateFiles([pdf()], 'paper')).toBeNull();
    expect(validateFiles([pdf(), pdf()], 'paper')).toContain('一篇');
    expect(validateFiles([new File(['x'], 'a.docx')], 'references')).toContain('仅支持');
    expect(validateFiles([new File([], 'a.pdf')], 'paper')).toContain('空');
    expect(validateFiles([new File(['x'], 'a.pdf', { type: 'text/html' })], 'paper')).toContain('不符');
    expect(validateFiles(Array(limits.references + 1).fill(pdf()), 'references')).toContain('最多');
    const large = pdf(); Object.defineProperty(large, 'size', {value: limits.fileBytes + 1});
    expect(validateFiles([large], 'paper')).toContain('单个');
    expect(validateFiles([pdf()], 'paper', [{size: limits.totalBytes} as File])).toContain('总大小');
  });
});
it('下载文件名支持中文并清理路径、控制字符', () => {
  expect(downloadFilename("attachment; filename*=UTF-8''%E6%9F%A5%E6%96%B0.md")).toBe('查新.md');
  expect(downloadFilename('attachment; filename="../../report.md"')).toBe('report.md');
  expect(() => downloadFilename(null)).toThrow(ApiError);
});
it('归一化错误不暴露服务端异常', () => {
  expect(normalizeError(new Error('secret key')).message).not.toContain('secret');
  expect(normalizeError(new DOMException('', 'TimeoutError')).code).toBe('timeout');
  expect(() => safeApiUrl('https://attacker.example/report')).toThrow();
});
it('兼容当前后端，阶段映射与重连退避', () => {
  expect(snapshotSchema.parse({task_id:'a', status:'running', created_at:'x', updated_at:'x', error:null, result:null}).progress).toBeUndefined();
  expect(stageIndex('validate_evidence')).toBe(4);
  expect(retryDelay(0)).toBe(1500); expect(retryDelay(10)).toBe(30000); expect(retryDelay(0, true)).toBe(15000);
});
it('缺失论文时阻止提交，播报错误并聚焦上传框', async () => {
  const submit = vi.fn();
  render(<UploadView paper={null} references={[]} onFiles={vi.fn()} onSubmit={submit} busy={false} error={null}/>);
  await userEvent.click(screen.getByRole('button', { name:'开始查新' }));
  expect(screen.getByText('请先上传论文 PDF')).toBeVisible();
  expect(screen.getByRole('button', {name:'选择论文 PDF'})).toHaveFocus(); expect(submit).not.toHaveBeenCalled();
  expect(screen.queryByRole('button', {name:'选择参考文献'})).not.toBeInTheDocument();
  expect(screen.queryByText('上传参考文献')).not.toBeInTheDocument();
});
it('键盘文件入口和拖放均可选择文件', async () => {
  const onFiles = vi.fn(); render(<UploadView paper={null} references={[]} onFiles={onFiles} onSubmit={vi.fn()} busy={false} error={null}/>);
  const button = screen.getByRole('button', {name:'选择论文 PDF'}); button.focus();
  const input = screen.getByLabelText('论文文件'); const click = vi.spyOn(input, 'click');
  await userEvent.keyboard('{Enter}'); expect(click).toHaveBeenCalled();
  fireEvent.drop(button, {dataTransfer:{files:[pdf()]}}); expect(onFiles).toHaveBeenCalled();
});
it('Markdown 支持表格、禁止原始 HTML、危险链接和外部图片', () => {
  const {container} = render(<Markdown text={'# 报告\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n<script>alert(1)</script>\n\n[x](javascript:alert(1))\n\n![tracking](https://example.com/pixel)'}/>);
  expect(screen.getByRole('table')).toBeVisible(); expect(container.querySelector('script')).toBeNull(); expect(container.querySelector('img')).toBeNull(); expect(container.querySelector('a')?.getAttribute('href')).not.toContain('javascript:');
});
it('结构化报告回放区分运行超时与模型判断证据不足', () => {
  const run = snapshotSchema.parse({task_id:'replay', status:'succeeded', created_at:'x', updated_at:'x', error:null, report:null,
    result:{report:{paper_id:'paper', conclusions:[
      {novelty_point_id:'NP-1', review_status:'insufficient_evidence', incomplete_reason:'budget_exhausted', verdict:null, summary:'核验未完成'},
      {novelty_point_id:'NP-2', review_status:'insufficient_evidence', incomplete_reason:'semantic_evidence', verdict:null, summary:'现有材料不足'},
      {novelty_point_id:'NP-3', review_status:'reviewed', verdict:'partially_novel', summary:'已完成'},
    ], limitations:[], missing_references:[], missing_baselines:[], citation_issues:[]}}});
  render(<ReportView run={run} onClose={vi.fn()}/>);
  expect(screen.getByText(/NP-1 · 核验超时或预算耗尽，尚未完成/)).toBeVisible();
  expect(screen.getByText(/NP-2 · 现有证据不足，无法裁定/)).toBeVisible();
  expect(screen.getByText(/NP-3 · 部分新颖/)).toBeVisible();
});

it('后端错误码白名单映射且不泄露原始异常串', () => {
  expect(runFailureMessage({ code: 'model_budget_exhausted', message: 'raw', retryable: false })).toContain('预算已用尽');
  expect(runFailureMessage({ code: 'paper_parse_failed', message: 'raw', retryable: false })).toContain('论文解析失败');
  expect(runFailureMessage('API_KEY=secret')).not.toContain('secret');
});

it('简版报告支持按查新结论筛选查新点', async () => {
  const report = conciseReportSchema.parse({
    schema_version: 1, title: '筛选测试', title_en: null, compiled_on: '2026-12-09',
    purpose: '目的', technical_summary: '要点', scope: '范围',
    search: { sources: ['arXiv'], terms: ['a'], planned_queries: [], metadata_sources: [], metadata_note: '' },
    references: [],
    points: [
      { number: 1, claim: '主张一：新颖方法', review_status: 'reviewed', incomplete_reason: null, verdict: 'novel', verdict_label: '具备新颖性', summary: '新颖', verdict_reason: null, evidence_note: null, comparisons: [] },
      { number: 2, claim: '主张二：部分新颖', review_status: 'reviewed', incomplete_reason: null, verdict: 'partially_novel', verdict_label: '部分新颖', summary: '部分', verdict_reason: null, evidence_note: null, comparisons: [] },
    ],
    comparison_scope: '范围', limitations: [], generation_note: '注',
  });
  render(<ConciseArticle report={report}/>);
  expect(screen.getByText('主张一：新颖方法')).toBeVisible();
  expect(screen.getByText('主张二：部分新颖')).toBeVisible();
  await userEvent.click(screen.getByRole('button', { name: '新颖 (1)' }));
  expect(screen.getByText('主张一：新颖方法')).toBeVisible();
  expect(screen.queryByText('主张二：部分新颖')).not.toBeInTheDocument();
});

it('最近任务记录支持保存、去重与 404 移除，进度页展示纠错计数', () => {
  window.localStorage.clear();
  saveRecentRun({ task_id: 't1', filename: 'a.pdf', created_at: '2026-12-09T00:00:00Z' });
  saveRecentRun({ task_id: 't2', filename: 'b.pdf', created_at: '2026-12-09T00:01:00Z' });
  expect(loadRecentRuns().map(r => r.task_id)).toEqual(['t2', 't1']);
  removeRecentRun('t2');
  expect(loadRecentRuns().map(r => r.task_id)).toEqual(['t1']);

  const snap = snapshotSchema.parse({
    task_id: 't1', status: 'running', created_at: 'x', updated_at: 'x', error: null,
    progress: { stage: 'research', round: 1, corrections: { counts: { resolved: 2 }, unresolved_correction_ids: [], event_count: 2 } },
  });
  render(<ProgressView snapshot={snap} reconnecting={false}/>);
  expect(screen.getByText(/已记录 2 次/)).toBeVisible();
});
