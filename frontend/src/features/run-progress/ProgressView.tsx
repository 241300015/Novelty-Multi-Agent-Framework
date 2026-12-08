import { Check, ChevronLeft, Clock3, Radio } from 'lucide-react';
import { useState } from 'react';
import { api, normalizeError } from '../../api/client';
import { stageIndex, stageLabels, type RunSnapshot } from '../../api/contracts';

interface Props {
  snapshot: RunSnapshot | null;
  reconnecting: boolean;
  onBackToWorkspace?: () => void;
}

export function ProgressView({ snapshot, reconnecting, onBackToWorkspace }: Props) {
  const current = snapshot?.progress ? stageIndex(snapshot.progress.stage) : -1;
  const hasStage = current >= 0 && snapshot?.status === 'running';
  const round = snapshot?.progress?.round ?? 0;
  const corrections = snapshot?.progress?.corrections;
  const [sending, setSending] = useState(false);
  const [answered, setAnswered] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const approval = snapshot?.model_approval;

  async function decide(allowed: boolean) {
    if (!snapshot || !approval) return;
    setSending(true);
    setError(null);
    try {
      await api.decideModelSwitch(snapshot.task_id, approval.request_id, allowed);
      setAnswered(approval.request_id);
    } catch (cause) {
      setError(normalizeError(cause).message);
    } finally {
      setSending(false);
    }
  }

  return (
    <section className="panel progress-view" aria-labelledby="progress-title">
      <div className="workspace-intro">
        <p className="workspace-kicker" lang="en">Research in progress</p>
        <h1 id="progress-title">{snapshot?.status === 'queued' ? '任务排队中' : snapshot ? '正在查新' : '正在恢复任务'}</h1>
        <p className="connection" role="status">
          <Radio size={18} aria-hidden="true"/>{reconnecting ? '连接中断，正在重连' : '离开页面后，任务仍会继续运行'}
        </p>
        {snapshot && <p className="task-id"><span>任务编号</span> {snapshot.task_id}</p>}
        {corrections && corrections.event_count > 0 && (
          <p className="correction-status" role="status">
            <span>自动纠错</span> 已记录 {corrections.event_count} 次
            {corrections.unresolved_correction_ids.length > 0 ? `（待处理 ${corrections.unresolved_correction_ids.length} 项）` : '（已全部收敛）'}
          </p>
        )}
        {onBackToWorkspace && (
          <div className="progress-back-wrap">
            <button type="button" className="reader-action" onClick={onBackToWorkspace}>
              <ChevronLeft size={18} aria-hidden="true"/>返回工作台
            </button>
          </div>
        )}
      </div>
      <div className="run-sequence">
        {approval && (
          <div className="model-decision" role="alertdialog" aria-labelledby="model-switch-title" aria-describedby="model-switch-message">
            <h2 id="model-switch-title">等待模型切换确认</h2>
            <p id="model-switch-message">{approval.message}</p>
            <div className="decision-actions">
              <button type="button" disabled={sending || answered === approval.request_id} onClick={() => void decide(true)}>允许切换到{approval.target_label}</button>
              <button type="button" disabled={sending || answered === approval.request_id} onClick={() => void decide(false)}>拒绝并中断</button>
            </div>
            {answered === approval.request_id && <p role="status">已提交决定，等待任务状态更新。</p>}
            {error && <p className="field-error" role="alert">{error}</p>}
          </div>
        )}
        {hasStage ? (
          <>
            <div className="sequence-title">
              <h2>研究进度</h2>
              <p role="status">第 {current + 1} / {stageLabels.length} 阶段{round > 1 && current >= 2 && current <= 4 ? ` · 正在补充检索 · 第 ${round} 轮` : ''}</p>
            </div>
            <ol className="run-steps">
              {stageLabels.map((label, index) => (
                <li key={label} className={index < current ? 'step-past' : undefined} aria-current={index === current ? 'step' : undefined}>
                  <span aria-hidden="true" className="step-marker">{index < current ? <Check size={16}/> : String(index + 1).padStart(2, '0')}</span>
                  <span>{label}</span>
                  {index === current && <span className="current-label">进行中</span>}
                </li>
              ))}
            </ol>
          </>
        ) : (
          <div className="indeterminate"><Clock3 size={38} strokeWidth={1.25} aria-hidden="true"/><p>任务状态将自动更新</p></div>
        )}
      </div>
    </section>
  );
}
