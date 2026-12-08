import { useEffect, useId, useRef, useState } from 'react';
import { attachWeave } from './attachWeave';
import './lunar-weave.css';

const reducedMotion = '(prefers-reduced-motion: reduce)';
const artPath = `${import.meta.env.BASE_URL}art/`;

export default function LunarWeave() {
  const [paused, setPaused] = useState(() => window.matchMedia?.(reducedMotion).matches ?? false);
  const surface = useRef<HTMLDivElement>(null);
  const silk = useRef<HTMLImageElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);
  const helpId = useId();

  useEffect(() => {
    const media = window.matchMedia?.(reducedMotion);
    const onChange = () => setPaused(media.matches);
    media?.addEventListener('change', onChange);
    return () => media?.removeEventListener('change', onChange);
  }, []);

  useEffect(() => {
    if (!surface.current || !silk.current || !canvas.current) return;
    return attachWeave(surface.current, silk.current, canvas.current, paused, () => setPaused(value => !value));
  }, [paused]);

  return (
    <div className="cover-art">
      <div
        ref={surface}
        className="lunar-surface"
        data-paused={paused}
        role="group"
        tabIndex={0}
        aria-label="互动封面"
        aria-describedby={helpId}
        onKeyDown={event => {
          if (event.key === ' ') {
            event.preventDefault();
            if (!event.repeat) setPaused(value => !value);
          }
        }}
      >
        <div className="lunar-impression">
          <img
            className="lunar-print"
            src={artPath + 'lunar-plate.webp'}
            srcSet={`${artPath}lunar-plate-960.webp 960w, ${artPath}lunar-plate.webp 1440w`}
            sizes="(max-width: 900px) 960px, 1440px"
            alt=""
            width="1440"
            height="854"
            draggable="false"
            decoding="async"
            fetchPriority="high"
          />
          <img
            ref={silk}
            className="lunar-print lunar-silk"
            src={artPath + 'woven-silk.webp'}
            srcSet={`${artPath}woven-silk-960.webp 960w, ${artPath}woven-silk.webp 1440w`}
            sizes="(max-width: 900px) 960px, 1440px"
            alt=""
            width="1440"
            height="854"
            draggable="false"
            decoding="async"
            fetchPriority="high"
          />
          <canvas ref={canvas} className="lunar-threads" aria-hidden="true" />
        </div>
      </div>
      <span id={helpId} className="lunar-assistive">黑色月面前交织着绯红与淡紫色丝线。拖动或按方向键拨弦，轻点封面或按空格暂停与继续。</span>
    </div>
  );
}
