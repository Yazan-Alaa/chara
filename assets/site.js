// CHARA TECH site script. Strings that the demos write come from the page language.
var L = document.documentElement.lang === 'en'
  ? { working: 'Running', min: 'min', sec: 'seconds' }
  : { working: 'يشتغل', min: 'دقيقة', sec: 'ثانية' };
class DCLogic {}
class Component extends DCLogic {
componentDidMount() {
this._ts = []; this._ios = []; this._off = [];
this.start3D();
document.querySelectorAll('[data-demo]').forEach((el) => this.demo(el));
const show = document.querySelector('.show');
if ('IntersectionObserver' in window) {
const io = new IntersectionObserver((es) => show.classList.toggle('go', es[es.length - 1].isIntersecting));
io.observe(show); this._ios.push(io);
}
}
demo(el) {
const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const btn = el.querySelector('[data-run]'), stat = el.querySelector('[data-stat]');
const num = el.querySelector('[data-num]'), unit = el.querySelector('[data-unit]');
const parts = Array.from(el.querySelectorAll('.pin, .v')), done = stat.textContent;
let mine = [], raf = 0;
const pad = (n) => String(n).padStart(2, '0');
const run = () => {
if (reduce) return;
mine.forEach(clearTimeout); mine = []; cancelAnimationFrame(raf);
parts.forEach((p) => p.classList.remove('on'));
el.classList.add('wait'); stat.textContent = L.working;
parts.forEach((p, i) => { const t = setTimeout(() => { p.classList.add('on'); if (i === parts.length - 1) { stat.textContent = done; el.classList.remove('wait'); } }, 500 + i * 450); mine.push(t); this._ts.push(t); });
if (num) {
const t0 = performance.now(), dur = 2300;
const step = (now) => {
const p = Math.min(1, Math.max(0, (now - t0) / dur)), s = Math.round(3600 - 3580 * (1 - Math.pow(1 - p, 4)));
num.textContent = s >= 60 ? pad(Math.floor(s / 60)) + ':' + pad(s % 60) : String(s);
unit.textContent = s >= 60 ? L.min : L.sec;
if (p < 1) raf = this._raf = requestAnimationFrame(step);
};
raf = this._raf = requestAnimationFrame(step);
}
};
btn.addEventListener('click', run);
this._off.push(() => btn.removeEventListener('click', run));
if (!reduce && 'IntersectionObserver' in window) {
const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); run(); } }, { threshold: 0.6 });
io.observe(stat.closest('.paper')); this._ios.push(io);
}
}
start3D() {
const self = this;
try {
const cv = document.querySelector('[data-logo3d]');
if (!window.THREE || !cv) return;
  const T = THREE;
  const renderer = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(Math.max(window.devicePixelRatio || 1, 2), 3));
  renderer.outputEncoding = T.sRGBEncoding;
  const scene = new T.Scene();
  const camera = new T.PerspectiveCamera(32, 1, 1, 5000);

  scene.add(new T.HemisphereLight(0xfff4ea, 0x1a1410, 0.64));
  const key = new T.DirectionalLight(0xffffff, 0.98); key.position.set(-260, 320, 520); scene.add(key);
  const rim = new T.DirectionalLight(0xff6b2c, 0.9); rim.position.set(420, -120, -260); scene.add(rim);
  const fill = new T.DirectionalLight(0xffffff, 0.16); fill.position.set(300, 80, 300); scene.add(fill);

  const lin = (h) => new T.Color(h).convertSRGBToLinear();
  const WHITE = new T.MeshStandardMaterial({ color: lin(0xf2f0ec), roughness: 0.4, metalness: 0.1 });
  const ORANGE = new T.MeshStandardMaterial({ color: lin(0xff6b2c), roughness: 0.45, metalness: 0.05, emissive: lin(0x8a2600), emissiveIntensity: 0.6 });

  const P = (x, y) => new T.Vector2(x, -y);
  // every letter is one solid outline, so there are no joints between pieces
  function extrude(shape, depth, mat, b = 1) {
    const g = new T.ExtrudeGeometry(shape, { depth, bevelEnabled: true, bevelThickness: b * 1.2, bevelSize: b, bevelSegments: 4 });
    g.translate(0, 0, -depth / 2);
    // smooth the curved sides, keep the flat faces and the sharp corners
    const pos = g.attributes.position, nor = g.attributes.normal, side = g.groups[1], near = {}, faces = [];
    const v = [0, 1, 2].map(() => new T.Vector3());
    const id = (i) => [pos.getX(i), pos.getY(i), pos.getZ(i)].map((n) => Math.round(n * 1000)).join();
    for (let i = side.start; i < side.start + side.count; i += 3) {
      v.forEach((p, k) => p.fromBufferAttribute(pos, i + k));
      const area = v[1].sub(v[0]).cross(v[2].sub(v[0])).clone();
      const f = { i, area, unit: area.clone().normalize() };
      faces.push(f);
      for (let k = 0; k < 3; k++) (near[id(i + k)] = near[id(i + k)] || []).push(f);
    }
    faces.forEach((f) => { for (let k = 0; k < 3; k++) {
      const n = new T.Vector3();
      near[id(f.i + k)].forEach((o) => { if (o.unit.dot(f.unit) > 0.8) n.add(o.area); });
      n.normalize(); nor.setXYZ(f.i + k, n.x, n.y, n.z);
    } });
    return new T.Mesh(g, mat);
  }
  const A = (cx, cy, r, a0, a1) => Array.from({ length: 33 }, (_, i) => { const a = (a0 + (a1 - a0) * i / 32) * Math.PI / 180; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
  const pts = (list) => list.map(([x, y]) => P(x, y)).filter((p, i, all) => !i || p.distanceTo(all[i - 1]) > 0.01);
  function solid(list, depth, mat, hole, b) {
    const s = new T.Shape(pts(list));
    if (hole) s.holes.push(new T.Path(pts(hole)));
    return extrude(s, depth, mat, b);
  }
  const box = (x, y, w, h, depth, mat) => solid([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], depth, mat);
  const group = (items, cx, cy) => { const g = new T.Group(); items.forEach((m) => { m.position.x -= cx; m.position.y += cy; g.add(m); }); g.position.set(cx, -cy, 0); return g; };

  // the چ mark, 120 units square
  const D1 = 22, W1 = 16;

  const bowl = group([solid([[98, 22], ...A(46, 52, 30, 270, 180), ...A(46, 68, 30, 180, 90), [98, 98], [98, 82], ...A(46, 68, 14, 90, 180), ...A(46, 52, 14, 180, 270), [98, 38]], D1, WHITE)], 60, 60);
  const dots = [[54, 44], [74, 44], [64, 62]].map(([x, y]) => group([box(x, y, 14, 14, 16, ORANGE)], x + 7, y + 7));
  dots.forEach((d) => { d.position.z = 6; });
  const markInner = new T.Group(); markInner.add(bowl, ...dots); markInner.position.set(-60, 60, 0);
  const markG = new T.Group(); markG.add(markInner); markG.position.set(60, -60, 0);

  // CHARA letters, drawn on the 346-wide wordmark grid, then slanted
  const W2 = 16, D2 = 18;

  const letA = (x) => [solid([[x - 8, 68], ...A(x + 18, 18, 26, 180, 270), ...A(x + 26, 18, 26, 270, 360), [x + 52, 68], [x + 36, 68], ...A(x + 26, 18, 10, 360, 270), ...A(x + 18, 18, 10, 270, 180), [x + 8, 68]], D2, WHITE), box(x + 14, 30, 16, 16, D2 + 4, ORANGE)];
  const letterParts = [
    [solid([[50, -8], ...A(24, 18, 26, 270, 180), ...A(24, 42, 26, 180, 90), [50, 68], [50, 52], ...A(24, 42, 10, 90, 180), ...A(24, 18, 10, 180, 270), [50, 8]], D2, WHITE)],
    [solid([[70, -8], [86, -8], [86, 22], [114, 22], [114, -8], [130, -8], [130, 68], [114, 68], [114, 38], [86, 38], [86, 68], [70, 68]], D2, WHITE)],
    letA(150),
    [solid([[214, -8], ...A(248, 16, 24, 270, 427.5), [275.4, 68], [256.6, 68], [239.5, 40], [230, 40], [230, 68], [214, 68]], D2, WHITE, [[230, 8], ...A(248, 16, 8, 270, 450), [230, 24]])],
    letA(294)
  ];
  const centers = [28, 100, 172, 244, 316];
  const letters = letterParts.map((parts, i) => group(parts, centers[i], 30));
  const W3 = 5, D3 = 7;
  const line = group([box(0, 92, 214, 6, 8, ORANGE)], 0, 95);

  const techParts = [
    [[231.5, 81.5], [254.5, 81.5], [254.5, 86.5], [245.5, 86.5], [245.5, 104.5], [240.5, 104.5], [240.5, 86.5], [231.5, 86.5]],
    [[259.5, 81.5], [279.5, 81.5], [279.5, 86.5], [264.5, 86.5], [264.5, 90.5], [275, 90.5], [275, 95.5], [264.5, 95.5], [264.5, 99.5], [279.5, 99.5], [279.5, 104.5], [259.5, 104.5]],
    [[284.5, 81.5], [304.5, 81.5], [304.5, 86.5], [289.5, 86.5], [289.5, 99.5], [304.5, 99.5], [304.5, 104.5], [284.5, 104.5]],
    [[309.5, 81.5], [314.5, 81.5], [314.5, 90.5], [325.5, 90.5], [325.5, 81.5], [330.5, 81.5], [330.5, 104.5], [325.5, 104.5], [325.5, 95.5], [314.5, 95.5], [314.5, 104.5], [309.5, 104.5]]
  ].map((p) => [solid(p, D3, WHITE, null, 0.5)]);
  const tech = group(techParts.flat(), 281, 93);
  const wordInner = new T.Group(); wordInner.add(...letters, line, tech);
  const shear = new T.Group(); shear.add(wordInner);
  shear.matrixAutoUpdate = false;
  const wordG = new T.Group(); wordG.add(shear);
  wordG.position.set(165, -13, 0);

  const lock = new T.Group(); lock.add(markG, wordG);
  const pivot = new T.Group(); pivot.add(lock);
  lock.position.set(-255, 60, 0);
  scene.add(pivot);

  const sc2 = document.createElement('canvas'); sc2.width = sc2.height = 128;
  const g2 = sc2.getContext('2d'); const rg = g2.createRadialGradient(64, 64, 0, 64, 64, 64);
  rg.addColorStop(0, 'rgba(0,0,0,0.9)'); rg.addColorStop(0.45, 'rgba(0,0,0,0.5)'); rg.addColorStop(1, 'rgba(0,0,0,0)');
  g2.fillStyle = rg; g2.fillRect(0, 0, 128, 128);
  const glow = new T.Mesh(new T.PlaneGeometry(2, 2), new T.MeshBasicMaterial({ map: new T.CanvasTexture(sc2), transparent: true, opacity: 0, depthWrite: false }));
  glow.rotation.x = -Math.PI / 2;
  const shadowG = new T.Group(); shadowG.add(glow); shadowG.position.set(0, -118, 0); scene.add(shadowG);

  const clamp01 = (v) => Math.max(0, Math.min(1, v));
  const prog = (t, a, d) => clamp01((t - a) / d);
  const outCubic = (p) => 1 - Math.pow(1 - p, 3);
  const outBack = (p) => { const c = 1.6; return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2); };
  const outBounce = (p) => { const n = 7.5625, d = 2.75; if (p < 1 / d) return n * p * p; if (p < 2 / d) return n * (p -= 1.5 / d) * p + .75; if (p < 2.5 / d) return n * (p -= 2.25 / d) * p + .9375; return n * (p -= 2.625 / d) * p + .984375; };
  const REST_Y = -0.34, REST_X = 0.16;
  let tiltX = 0, tiltY = 0, curTX = 0, curTY = 0;

  function frame(t) {
    const s = prog(t, 0, 1.8), se = outBack(s);
    markG.rotation.y = (1 - outCubic(s)) * -3.2;
    markG.rotation.x = (1 - outCubic(s)) * 0.5;
    const sc = 0.5 + 0.5 * se; markG.scale.set(sc, sc, sc);
    markG.visible = t > 0.02;
    dots.forEach((d, n) => {
      const p = prog(t, 1.25 + n * 0.16, 0.9);
      d.visible = p > 0;
      d.position.y = (-(n === 2 ? 69 : 51)) + (1 - outBounce(p)) * 280;
      d.rotation.x = (1 - outCubic(p)) * 4.2;
      d.rotation.y = (1 - outCubic(p)) * 1.6;
    });
    letters.forEach((l, n) => {
      const p = prog(t, 2.0 + n * 0.11, 0.7), e = outBack(p);
      l.visible = p > 0;
      l.scale.set(Math.max(0.001, e), Math.max(0.001, e), Math.max(0.001, e));
      l.rotation.x = (1 - outCubic(p)) * -1.4;
    });
    const lp = outCubic(prog(t, 3.0, 0.7));
    line.scale.set(Math.max(0.001, lp), 1, 1); line.visible = lp > 0;
    const tp = outBack(prog(t, 3.3, 0.6)); tech.visible = tp > 0; tech.scale.set(Math.max(.001, tp), Math.max(.001, tp), Math.max(.001, tp));
    const k = Math.tan(12 * Math.PI / 180);
    shear.matrix.set(1, k, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1); shear.matrixWorldNeedsUpdate = true;
    const idle = Math.max(0, t - 4.2);
    const ramp = clamp01(idle / 1.2);
    pivot.rotation.y = REST_Y + Math.sin(idle * 0.7) * 0.6 * ramp + curTY;
    pivot.rotation.x = REST_X + Math.sin(idle * 0.5 + 1) * 0.12 * ramp + curTX;
    pivot.position.y = Math.sin(idle * 1.2) * 10 * ramp;
    const bob = pivot.position.y;
    const appear = 0.55 * outCubic(prog(t, 0.3, 1.6)) + 0.45 * outCubic(prog(t, 2.0, 1.2));
    shadowG.rotation.y = pivot.rotation.y;
    const lift = 1 - bob * 0.015;
    glow.scale.set(290 * appear * lift + 0.01, 40 * appear * lift + 0.01, 1);
    glow.material.opacity = 0.8 * appear * Math.max(0.3, 1 - bob * 0.03);
    renderer.render(scene, camera);
  }

  function resize() {
    const w = cv.clientWidth || 1, h = cv.clientHeight || 1;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    const halfW = 300, halfH = 132, fov = camera.fov * Math.PI / 180;
    const dH = halfH / Math.tan(fov / 2), dW = halfW / (Math.tan(fov / 2) * camera.aspect);
    camera.position.set(0, 0, Math.max(dH, dW) * 1.12);
    camera.lookAt(0, 0, 0);
    camera.updateProjectionMatrix();
  }
  resize();
  self._ro3 = new ResizeObserver(resize); self._ro3.observe(cv);
  self._r3 = renderer;
  const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const start = performance.now();
  const loop = (now) => {
    curTX += (tiltX - curTX) * 0.08; curTY += (tiltY - curTY) * 0.08;
    if (cv.getBoundingClientRect().bottom > 0) frame(reduce ? 5.4 + (now - start) / 1000 * 0.6 : (now - start) / 1000);
    self._raf3 = requestAnimationFrame(loop);
  };
  self._raf3 = requestAnimationFrame(loop);
  cv.addEventListener('pointermove', (e) => {
    const r = cv.getBoundingClientRect();
    tiltY = ((e.clientX - r.left) / r.width - 0.5) * 1.1;
    tiltX = ((e.clientY - r.top) / r.height - 0.5) * 0.6;
  });
  cv.addEventListener('pointerleave', () => { tiltX = 0; tiltY = 0; });
} catch (e) {}
}

componentWillUnmount() {
cancelAnimationFrame(this._raf3); cancelAnimationFrame(this._raf);
if (this._ro3) this._ro3.disconnect();
if (this._r3) this._r3.dispose();
(this._ts || []).forEach(clearTimeout);
(this._ios || []).forEach((io) => io.disconnect());
(this._off || []).forEach((f) => f());
}
renderVals() { return {}; }
}
new Component().componentDidMount();

// page chrome: sticky nav state, scroll reveal, current year
(function () {
  var nav = document.querySelector('.topbar');
  var onScroll = function () { if (nav) nav.classList.toggle('stuck', window.scrollY > 24); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var els = document.querySelectorAll('.rv');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('seen'); }); }
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (e) { io.observe(e); });
  }
  document.querySelectorAll('[data-year]').forEach(function (e) { e.textContent = new Date().getFullYear(); });
})();
