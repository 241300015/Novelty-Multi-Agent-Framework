import { useEffect, useRef, useState } from 'react';
import { api, normalizeError } from '../../api/client';
import { stageIndex, stageLabels, stages, type RunSnapshot } from '../../api/contracts';

export type UiStyle = 'apple' | 'google';

interface Props {
  snapshot: RunSnapshot | null;
  reconnecting: boolean;
  uiStyle?: UiStyle;
}

const stageDescriptions = [
  '解析 PDF 全文结构、章节层级、图表标题与参考文献列表。',
  '将论文核心技术贡献拆解为彼此独立、可核验的查新点单元。',
  '为每个查新点规划多路互补检索策略与同义扩展关键词。',
  '在 arXiv 与外部文献库召回候选论文，并精读锁定关键对比段落。',
  '交叉核验证据充分性；若证据不足将自动触发补充检索轮次。',
  '汇总各查新点裁定理由、缺失基线与引用问题，生成结构化报告。',
];

export function ProgressView({ snapshot, reconnecting, uiStyle = 'apple' }: Props) {
  const activeStage = snapshot?.progress ? stageIndex(snapshot.progress.stage) : 0;
  const hasProgress = Boolean(snapshot?.progress && snapshot.status === 'running');
  const [inspectStage, setInspectStage] = useState(activeStage);
  const [sending, setSending] = useState(false);
  const [answered, setAnswered] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  // Apple 3D 手牌拖拽状态
  const [dragFloatOffset, setDragFloatOffset] = useState(0);
  const [isDragging, setIsDragging] = useState(false);
  const wheelRef = useRef<HTMLDivElement>(null);
  const wheelLock = useRef(false);
  const dragState = useRef<{ downX: number | null; lastX: number; lastT: number; velocity: number }>({
    downX: null,
    lastX: 0,
    lastT: 0,
    velocity: 0,
  });

  useEffect(() => {
    if (hasProgress) {
      setInspectStage(activeStage);
    }
  }, [activeStage, hasProgress]);

  useEffect(() => {
    if (uiStyle !== 'apple') return;
    const onWheel = (e: WheelEvent) => {
      if (isDragging) return;
      const delta = e.deltaY || e.deltaX;
      if (Math.abs(delta) < 10 || wheelLock.current) return;
      e.preventDefault();
      wheelLock.current = true;
      setInspectStage(prev => Math.max(0, Math.min(stages.length - 1, prev + (delta > 0 ? 1 : -1))));
      window.setTimeout(() => {
        wheelLock.current = false;
      }, 450);
    };
    window.addEventListener('wheel', onWheel, { passive: false });
    return () => window.removeEventListener('wheel', onWheel);
  }, [uiStyle, isDragging]);

  useEffect(() => {
    if (uiStyle !== 'apple') return;
    const onMove = (e: PointerEvent) => {
      const ds = dragState.current;
      if (ds.downX === null) return;
      const dx = e.clientX - ds.downX;
      if (!isDragging && Math.abs(dx) > 6) {
        setIsDragging(true);
      }
      if (!isDragging && Math.abs(dx) <= 6) return;

      const now = performance.now();
      const dt = Math.max(8, now - ds.lastT);
      ds.velocity = (e.clientX - ds.lastX) / dt;
      ds.lastX = e.clientX;
      ds.lastT = now;

      const minOff = -inspectStage - 0.3;
      const maxOff = stages.length - 1 - inspectStage + 0.3;
      setDragFloatOffset(Math.max(minOff, Math.min(maxOff, -dx / 255)));
    };

    const onEnd = () => {
      const ds = dragState.current;
      if (ds.downX === null) return;
      if (isDragging) {
        const momentum = Math.max(-1.2, Math.min(1.2, -ds.velocity * 0.45));
        setInspectStage(prev =>
          Math.max(0, Math.min(stages.length - 1, Math.round(prev + dragFloatOffset + momentum)))
        );
        setDragFloatOffset(0);
        setIsDragging(false);
      }
      ds.downX = null;
    };

    window.addEventListener('pointermove', onMove);
    window.addEventListener('pointerup', onEnd);
    window.addEventListener('pointercancel', onEnd);
    return () => {
      window.removeEventListener('pointermove', onMove);
      window.removeEventListener('pointerup', onEnd);
      window.removeEventListener('pointercancel', onEnd);
    };
  }, [uiStyle, isDragging, inspectStage, dragFloatOffset]);

  const approval = snapshot?.model_approval;
  const decide = async (allowed: boolean) => {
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
  };

  const round = snapshot?.progress?.round ?? 0;
  const roundText =
    hasProgress && round > 1 && activeStage >= 2 && activeStage <= 4 ? ` · 补充检索第 ${round} 轮` : '';

  const stageStatusText = (index: number) => {
    if (!hasProgress) return snapshot?.status === 'queued' ? '排队中' : '等待中';
    if (index < activeStage) return '✓ 已完成';
    if (index === activeStage) return '● 运行中';
    return '等待中';
  };

  return (
    <section aria-labelledby="progress-title">
      <div className="orch-head">
        <div>
          <span className="orch-eyebrow">
            {snapshot?.status === 'queued' ? 'QUEUED' : hasProgress ? `STAGE 0${activeStage + 1} / 06${roundText}` : 'RESTORING'}
          </span>
          <h1 id="progress-title">
            {snapshot?.status === 'queued' ? '任务排队中' : snapshot ? '正在执行多智能体查新' : '正在恢复任务'}
          </h1>
        </div>
        <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
          <span className="chip-btn" role="status" style={{ cursor: 'default' }}>
            {reconnecting ? '连接中断，正在重连' : '离开页面后，任务仍会继续运行'}
          </span>
          {snapshot && (
            <span className="chip-btn" style={{ fontFamily: 'var(--mono)', cursor: 'default' }}>
              {snapshot.task_id}
            </span>
          )}
        </div>
      </div>

      {approval && (
        <div
          className="approval-dialog elevated"
          role="alertdialog"
          aria-labelledby="model-switch-title"
          aria-describedby="model-switch-message"
        >
          <div>
            <h2 id="model-switch-title">等待模型切换确认</h2>
            <p id="model-switch-message">{approval.message}</p>
            {answered === approval.request_id && (
              <p role="status" style={{ marginTop: 6, fontWeight: 500 }}>
                已提交决定，等待任务状态更新。
              </p>
            )}
            {error && (
              <p role="alert" style={{ marginTop: 6, color: 'var(--danger)' }}>
                {error}
              </p>
            )}
          </div>
          <div className="approval-actions">
            <button
              type="button"
              className="cta"
              disabled={sending || answered === approval.request_id}
              onClick={() => void decide(true)}
            >
              允许切换到{approval.target_label}
            </button>
            <button
              type="button"
              className="chip-btn"
              disabled={sending || answered === approval.request_id}
              onClick={() => void decide(false)}
            >
              拒绝并中断
            </button>
          </div>
        </div>
      )}

      {uiStyle === 'google' ? (
        <>
          <div className="g-rail">
            {stageLabels.map((label, index) => (
              <button
                key={label}
                type="button"
                className={`g-node ${index === inspectStage ? 'active' : ''}`}
                aria-current={hasProgress && index === activeStage ? 'step' : undefined}
                onClick={() => setInspectStage(index)}
              >
                <small>
                  0{index + 1} · {stageStatusText(index)}
                </small>
                <strong>{label}</strong>
              </button>
            ))}
          </div>
          <div className="g-lens">
            <div>
              <div className="orch-eyebrow" style={{ marginBottom: 6 }}>
                STAGE 0{inspectStage + 1}
              </div>
              <h2 style={{ margin: '0 0 8px', fontSize: 18, fontWeight: 500 }}>{stageLabels[inspectStage]}</h2>
              <p style={{ margin: 0, fontSize: 14, color: 'var(--ink-sub)', lineHeight: 1.65 }}>
                {stageDescriptions[inspectStage]}
              </p>
            </div>
            <div
              style={{
                background: 'var(--surface)',
                borderRadius: 14,
                padding: '14px 16px',
                display: 'grid',
                gap: 8,
                fontSize: 13,
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--ink-muted)' }}>阶段状态</span>
                <strong>{stageStatusText(inspectStage)}</strong>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--ink-muted)' }}>当前轮次</span>
                <strong>{round > 0 ? `第 ${round} 轮` : '首轮'}</strong>
              </div>
            </div>
          </div>
        </>
      ) : (
        <>
          <div
            ref={wheelRef}
            className={`wheel-stage ${isDragging ? 'grabbing' : ''}`}
            onPointerDown={e => {
              if (e.button !== 0) return;
              dragState.current = {
                downX: e.clientX,
                lastX: e.clientX,
                lastT: performance.now(),
                velocity: 0,
              };
              setIsDragging(false);
              setDragFloatOffset(0);
            }}
          >
            {stageLabels.map((label, i) => {
              const off = i - (inspectStage + dragFloatOffset);
              const abs = Math.abs(off);
              const isCenter = Math.abs(off) < 0.35;
              const tx = off * 255;
              const ty = Math.pow(abs, 1.35) * 14;
              const tz = -abs * 125;
              const ry = Math.max(-30, Math.min(30, -off * 14));
              const rz = off * 3.2;
              const sc = Math.max(0.76, 1 - abs * 0.11);
              const op = abs > 1 ? Math.max(0.12, 0.55 - (abs - 1) * 0.28) : 1 - abs * 0.18;
              const blur = isCenter ? 0 : Math.min(2.2, abs * 1.15);
              const z = 50 - Math.round(abs * 10);

              return (
                <article
                  key={label}
                  className={`wheel-card ${isCenter ? 'center' : ''}`}
                  aria-current={hasProgress && i === activeStage ? 'step' : undefined}
                  onClick={() => {
                    if (!isDragging) setInspectStage(i);
                  }}
                  style={{
                    transform: `translate3d(${tx}px, ${ty}px, ${tz}px) rotateY(${ry}deg) rotateZ(${rz}deg) scale(${sc})`,
                    opacity: op,
                    filter: blur < 0.05 ? 'none' : `blur(${blur.toFixed(2)}px)`,
                    zIndex: z,
                  }}
                >
                  <div>
                    <div
                      style={{
                        display: 'flex',
                        justifyContent: 'space-between',
                        fontFamily: 'var(--mono)',
                        fontSize: 11,
                        color: 'var(--info)',
                      }}
                    >
                      <span>STAGE 0{i + 1}</span>
                      <span>{stageStatusText(i)}</span>
                    </div>
                    <h2 style={{ margin: '12px 0 8px', fontSize: 19, fontWeight: 600, letterSpacing: '-0.02em' }}>
                      {label}
                    </h2>
                    <p style={{ margin: 0, fontSize: 12.5, color: 'var(--ink-sub)', lineHeight: 1.55 }}>
                      {stageDescriptions[i]}
                    </p>
                  </div>
                  <div
                    style={{
                      display: 'grid',
                      gridTemplateColumns: '1fr 1fr',
                      gap: 8,
                      background: 'rgba(255,255,255,0.45)',
                      padding: '10px 12px',
                      borderRadius: 14,
                      fontSize: 11.5,
                      boxShadow: 'inset 0 1px 0 rgba(255,255,255,0.75)',
                    }}
                  >
                    <div>
                      <span style={{ color: 'var(--ink-muted)', display: 'block' }}>阶段状态</span>
                      <strong>{stageStatusText(i)}</strong>
                    </div>
                    <div>
                      <span style={{ color: 'var(--ink-muted)', display: 'block' }}>执行轮次</span>
                      <strong>{round > 0 ? `第 ${round} 轮` : '首轮'}</strong>
                    </div>
                  </div>
                </article>
              );
            })}
          </div>

          <div className="scrubber-dots" aria-label="阶段快速跳转">
            {stageLabels.map((label, i) => (
              <button
                key={label}
                type="button"
                className={`s-dot ${i === inspectStage ? 'active' : ''}`}
                aria-label={`查看 ${label}`}
                onClick={() => setInspectStage(i)}
              />
            ))}
          </div>
          <p className="wheel-hint">点击任意侧牌居中 · 按住左右拖拽（支持轻甩惯性）· 页面内滚轮切牌</p>
        </>
      )}
    </section>
  );
}
