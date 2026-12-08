import { z } from 'zod';

const strings = z.array(z.string());
const workComparison = z.object({
  reference_number: z.number().int().positive().nullable(), unlinked_work_id: z.string().nullable(),
  adoption_note: z.string().nullable(), identity_note: z.string().nullable(), contributions: strings,
  material_reviews: strings, material_note: z.string().nullable(), relevance: strings,
  features: z.array(z.object({ feature: z.string(), reported_relation: z.string().nullable(), evidence_refs_verified: z.boolean(), assessment: z.string() })), scope_note: z.string().nullable(),
});
export const conciseReportSchema = z.object({
  schema_version: z.literal(1), title: z.string(), title_en: z.string().nullable(), compiled_on: z.string(),
  purpose: z.string(), technical_summary: z.string(), scope: z.string(),
  search: z.object({ sources: strings, terms: strings, planned_queries: strings, metadata_sources: strings, metadata_note: z.string() }),
  references: z.array(z.object({ number: z.number().int().positive(), title: z.string(), links: strings, contributions: strings })),
  points: z.array(z.object({
    number: z.number().int().positive(), claim: z.string(), review_status: z.string().nullable(), incomplete_reason: z.string().nullable(),
    verdict: z.string().nullable(), verdict_label: z.string(), summary: z.string(), verdict_reason: z.string().nullable(), evidence_note: z.string().nullable(),
    comparisons: z.array(workComparison),
  })),
  comparison_scope: z.string(), limitations: strings, generation_note: z.string(),
});
export type ConciseReport = z.infer<typeof conciseReportSchema>;

export const reportResourceSchema = z.object({
  report_resource_id: z.string(), source_run_id: z.string(), source_runtime_id: z.string(),
  source_run_status: z.string(), live_recovery_id: z.string(), assembly_id: z.string(),
  report_kind: z.string(), paper_id: z.string(), upstream_recomputed: z.boolean(),
  artifact_integrity: z.string(), semantic_status: z.string(),
  source_issues: z.array(z.object({ point_id: z.string(), review_status: z.string(), incomplete_reason: z.string().nullable() })),
  files: z.record(z.string(), z.object({ sha256: z.string(), bytes: z.number(), mime: z.string() })),
});
export type ReportResource = z.infer<typeof reportResourceSchema>;
export const stages = ['parse_paper', 'extract_points', 'plan_research', 'research', 'validate_evidence', 'render_report'] as const;
export const stageLabels = ['解析论文', '提取查新点', '规划检索任务', '检索并阅读文献', '核验文献证据', '生成查新报告'];
export const healthSchema = z.object({
  status: z.enum(['ready', 'degraded']),
  application: z.string(),
  workflow: z.string(),
});
export type HealthStatus = z.infer<typeof healthSchema>;

const correctionProgress = z.object({
  counts: z.record(z.string(), z.number()).default({}),
  unresolved_correction_ids: z.array(z.string()).default([]),
  event_count: z.number().int().nonnegative().default(0),
});

const conclusion = z.object({ novelty_point_id: z.string(), review_status: z.string(), incomplete_reason: z.string().nullable().optional(), verdict: z.string().nullable().optional(), verdict_reason: z.string().nullable().optional(), summary: z.string() });
export const snapshotSchema = z.object({
  task_id: z.string().min(1), status: z.enum(['queued', 'running', 'succeeded', 'failed']),
  created_at: z.string(), updated_at: z.string(),
  model_approval: z.object({ request_id: z.string(), source: z.string(), target: z.string(), target_label: z.string(), reason: z.string(), message: z.string() }).nullish(),
  error: z.union([z.string(), z.object({ code: z.string(), message: z.string(), retryable: z.boolean() })]).nullable(),
  progress: z.object({ stage: z.enum(stages), round: z.number().nullable().optional(), corrections: correctionProgress.nullish() }).nullish(),
  result: z.object({ report: z.object({ paper_id: z.string(), conclusions: z.array(conclusion), limitations: z.array(z.string()).default([]), missing_references: z.array(z.string()).default([]), missing_baselines: z.array(z.string()).default([]), citation_issues: z.array(z.string()).default([]) }) }).nullish(),
  report: z.object({
    available_formats: z.array(z.enum(['md', 'pdf'])),
    preview_url: z.string(),
    concise_url: z.string().nullish(),
    full_preview_url: z.string().nullish(),
    full_download_url: z.string().nullish(),
    has_incomplete_reviews: z.boolean().optional(),
    corrections_url: z.string().nullish(),
    downloads: z.object({ md: z.string().optional(), pdf: z.string().optional() }),
  }).nullish(),
});
export type RunSnapshot = z.infer<typeof snapshotSchema>;
export type Stage = typeof stages[number];
export type Phase = 'landing' | 'editing' | 'submitting' | RunSnapshot['status'] | 'previewing';
export function stageIndex(stage: Stage) { return stages.indexOf(stage); }
