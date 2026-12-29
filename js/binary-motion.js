const canvas = document.querySelector("#binary-motion");
const toggle = document.querySelector(".motion-toggle");
const context = canvas?.getContext("2d");

if (context && toggle) {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const patterns = ["01001101", "11001010", "00110101", "10110010", "01101001", "10010110"];
  const glyphSpacing = 11;
  const packetWidth = patterns[0].length * glyphSpacing;
  const lanes = [];
  let width = 0;
  let height = 0;
  let paused = false;
  let visible = true;
  let frame = 0;
  let lastTime = 0;

  function paint(elapsed = 0) {
    context.clearRect(0, 0, width, height);
    context.font = '600 13px ui-monospace, Consolas, monospace';
    context.textBaseline = "middle";
    const trackLength = width + 2 * packetWidth;

    for (const lane of lanes) {
      context.fillStyle = "rgba(168, 193, 246, 0.09)";
      context.fillRect(0, lane.y + 11, width, 1);

      for (const packet of lane.packets) {
        packet.offset = (packet.offset + lane.speed * elapsed) % trackLength;
        const x = lane.direction === 1 ? packet.offset - packetWidth : width - packet.offset;

        for (let index = 0; index < packet.bits.length; index++) {
          const head = lane.direction === 1 ? index : packet.bits.length - 1 - index;
          context.globalAlpha = 0.19 + head * 0.063;
          context.fillStyle = packet.color;
          context.fillText(packet.bits[index], x + index * glyphSpacing, lane.y);
        }
        context.globalAlpha = 1;
      }
    }
  }

  function tick(time) {
    const elapsed = lastTime ? Math.min((time - lastTime) / 1000, 0.06) : 0;
    paint(elapsed);
    lastTime = time;
    frame = requestAnimationFrame(tick);
  }

  function updateMotion() {
    cancelAnimationFrame(frame);
    lastTime = 0;
    toggle.hidden = reducedMotion.matches;
    toggle.textContent = paused ? "Play animation" : "Pause animation";
    if (!paused && visible && !document.hidden && !reducedMotion.matches) {
      frame = requestAnimationFrame(tick);
    }
  }

  function resize() {
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    const scale = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(height * scale);
    context.setTransform(scale, 0, 0, scale, 0, 0);

    lanes.length = 0;
    const trackLength = width + 2 * packetWidth;
    const packetCount = Math.max(1, Math.floor(trackLength / 146));

    for (let row = 0; row * 31 + 16 < height; row++) {
      const packets = [];
      for (let column = 0; column < packetCount; column++) {
        packets.push({
          bits: patterns[(row * 3 + column) % patterns.length],
          color: (row + 2 * column) % 7 === 0 ? "#ffd38c" : "#b2ceff",
          offset: (packetWidth + row * 41 + column * trackLength / packetCount) % trackLength
        });
      }
      lanes.push({
        y: row * 31 + 16,
        speed: 21 + row % 4 * 5,
        direction: row % 2 === 0 ? 1 : -1,
        packets
      });
    }
    paint();
  }

  toggle.addEventListener("click", () => {
    paused = !paused;
    updateMotion();
  });
  reducedMotion.addEventListener("change", updateMotion);
  document.addEventListener("visibilitychange", updateMotion);
  new ResizeObserver(resize).observe(canvas);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    updateMotion();
  }).observe(canvas);

  resize();
  updateMotion();
}
