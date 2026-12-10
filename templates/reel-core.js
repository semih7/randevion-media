// Shared helpers for RandeviON reels. Each reel defines window.render(t).
const $ = id => document.getElementById(id);
const cl = x => Math.max(0, Math.min(1, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const D = 0.45;
// fade/slide an element in at t0
function inn(el, t, t0, dy = 60) { if (typeof el === 'string') el = $(el); const p = eo((t - t0) / D); el.style.opacity = p; el.style.transform = `translateY(${(1 - p) * dy}px)`; }
// pop (scale) an element in at t0
function pop(el, t, t0) { if (typeof el === 'string') el = $(el); const p = eo((t - t0) / 0.5); el.style.opacity = p; el.style.transform = `scale(${0.8 + 0.2 * p})`; }
// scene visibility with crossfade [a,b]
function scene(id, t, a, b) { const f = 0.35; let o = 1; if (t < a || t > b) o = 0; else { if (t < a + f) o = (t - a) / f; if (t > b - f) o = Math.min(o, (b - t) / f); } $(id).style.opacity = o; $(id).style.display = o > 0 ? 'flex' : 'none'; }
// count a number from 0 to n
function count(el, t, t0, dur, n, fmt = v => v) { if (typeof el === 'string') el = $(el); el.textContent = fmt(Math.round(n * eo((t - t0) / dur))); }
