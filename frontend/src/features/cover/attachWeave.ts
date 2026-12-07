// The moon and silk are separate impressions from the supplied Lunar Weave artwork.
// A static image carries the idle pose. Only a user pluck needs a canvas redraw.
export function attachWeave(surface: HTMLElement, silk: HTMLImageElement, canvas: HTMLCanvasElement, paused: boolean, togglePause: () => void) {
  const events = new AbortController();
  const options = { signal: events.signal };
  let frame = 0;
  let visible = true;
  let pointer: number | null = null;
  let anchorX = .5;
  let anchorY = .5;
  let startX = 0, startY = 0, dragged = false;
  let x = 0, y = 0;
  let targetX = 0, targetY = 0;
  let speedX = 0, speedY = 0;
  let previous = 0;
  let ripple = 0, waveAge = 0;

  function paint() {
    if (!silk.complete || !silk.naturalWidth) return;
    const rect = canvas.getBoundingClientRect();
    const scale = Math.min(window.devicePixelRatio || 1, 2);
    const width = Math.round(rect.width * scale);
    const height = Math.round(rect.height * scale);
    if (!width || !height) return;
    if (canvas.width !== width || canvas.height !== height) {
      canvas.width = width;
      canvas.height = height;
    }
    const g = canvas.getContext('2d');
    if (!g) return;
    g.clearRect(0, 0, width, height);
    // Adjacent strips share their deformed boundary to keep the fine threads continuous.
    const strip = Math.max(2, Math.round(width / 180));
    const bend = (position: number) => Math.exp(-15 * (position - anchorX) ** 2);
    const edge = (position: number) => Math.round((position + x * bend(position)) * width);
    for (let left = 0; left < width; left += strip) {
      const right = Math.min(left + strip, width);
      const position = (left + right) / (2 * width);
      const front = Math.abs(position - anchorX) - waveAge * .65;
      const wave = ripple * Math.cos(front * 40) * Math.exp(-110 * front ** 2);
      const top = Math.round((y * bend(position) + wave) * height);
      const destinationX = edge(left / width);
      const destinationWidth = edge(right / width) - destinationX;
      if (destinationWidth > 0) {
        g.drawImage(silk, left / width * silk.naturalWidth, 0,
          (right - left) / width * silk.naturalWidth, silk.naturalHeight,
          destinationX, top, destinationWidth, height);
      }
    }
    surface.dataset.tension = 'true';
  }

  function advance(now: number) {
    frame = 0;
    const dt = previous ? Math.min((now - previous) / 1000, .033) : 1 / 60;
    previous = now;
    if (paused) {
      x = targetX; y = targetY;
    } else {
      const damping = pointer === null ? 11 : 22;
      speedX += ((targetX - x) * 170 - speedX * damping) * dt;
      speedY += ((targetY - y) * 170 - speedY * damping) * dt;
      x += speedX * dt; y += speedY * dt;
      ripple *= Math.exp(-5 * dt);
      waveAge += dt;
    }
    const moving = !paused && Math.abs(x - targetX) + Math.abs(y - targetY)
      + Math.abs(speedX) + Math.abs(speedY) + ripple > .0007;
    if (moving || targetX || targetY) paint();
    else delete surface.dataset.tension;
    if (moving) frame = requestAnimationFrame(advance);
  }

  function wake() {
    if (!frame && visible && !document.hidden) {
      previous = 0;
      frame = requestAnimationFrame(advance);
    }
  }
  function release() {
    pointer = null;
    delete surface.dataset.dragging;
    ripple = paused ? 0 : Math.min(.036, Math.hypot(x, y) * .28);
    waveAge = 0;
    targetX = targetY = 0;
    wake();
  }

  surface.addEventListener('pointerdown', event => {
    if (pointer !== null || event.button !== 0) return;
    const rect = canvas.getBoundingClientRect();
    startX = event.clientX; startY = event.clientY; dragged = false;
    anchorX = Math.max(0, Math.min(1, (event.clientX - rect.left) / rect.width));
    anchorY = (event.clientY - rect.top) / rect.height;
    pointer = event.pointerId;
    surface.setPointerCapture(pointer);
    surface.dataset.dragging = 'true';
  }, options);
  surface.addEventListener('pointermove', event => {
    if (pointer !== event.pointerId) return;
    const rect = canvas.getBoundingClientRect();
    if (Math.hypot(event.clientX - startX, event.clientY - startY) > 5) dragged = true;
    targetX = .095 * Math.tanh(5 * (event.clientX - startX) / rect.width);
    targetY = .19 * Math.tanh(4 * ((event.clientY - rect.top) / rect.height - anchorY));
    wake();
  }, options);
  const releasePointer = (event: PointerEvent) => { if (event.pointerId === pointer) release(); };
  surface.addEventListener('pointerup', event => {
    if (event.pointerId !== pointer) return;
    release();
    if (!dragged) togglePause();
  }, options);
  surface.addEventListener('pointercancel', releasePointer, options);
  surface.addEventListener('lostpointercapture', releasePointer, options);
  surface.addEventListener('keydown', event => {
    if (!event.key.startsWith('Arrow') || pointer !== null) return;
    event.preventDefault();
    anchorX = .5;
    targetX = event.key === 'ArrowLeft' ? -.07 : event.key === 'ArrowRight' ? .07 : 0;
    targetY = event.key === 'ArrowUp' ? -.13 : event.key === 'ArrowDown' ? .13 : 0;
    wake();
  }, options);
  surface.addEventListener('keyup', event => {
    if (event.key.startsWith('Arrow') && pointer === null) release();
  }, options);
  surface.addEventListener('blur', release, options);

  function updateVisibility() {
    surface.dataset.visible = String(visible && !document.hidden);
    if (!visible || document.hidden) {
      cancelAnimationFrame(frame);
      frame = 0;
      pointer = null;
      targetX = targetY = x = y = speedX = speedY = ripple = 0;
      delete surface.dataset.tension;
      delete surface.dataset.dragging;
    }
  }
  const observer = typeof IntersectionObserver === 'undefined' ? null : new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    updateVisibility();
  });
  observer?.observe(surface);
  document.addEventListener('visibilitychange', updateVisibility, options);
  updateVisibility();
  return () => {
    events.abort();
    observer?.disconnect();
    cancelAnimationFrame(frame);
    delete surface.dataset.tension;
    delete surface.dataset.dragging;
  };
}
