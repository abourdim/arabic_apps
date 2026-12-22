/* Captions that follow the voice. Used by teaser_ar.html, and by any hand-made video page (see references/custom-page.md).
   Every function takes the time, so the frame-by-frame capture stays exact. v = seconds since the cut, t = seconds since the start. */
const Spoken = (() => {
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), ease = x => { x = cl(x); return x * x * (3 - 2 * x) };
  const pop = x => { x = cl(x); return x ? 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2 : 0 };      // goes a little too far, then settles
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const isWord = s => /[\p{L}\p{N}]/u.test(s), isLatin = s => /^[\p{Script=Latin}\p{N}][\p{Script=Latin}\p{N}\p{M}\-‑.:\/+°%]*$/u.test(s);

  /* lines: ['كتاب المهام', '*مجاني!*'], *…* = key words painted yellow when they are spoken.
     times: [[start, end], …] one entry per word on the screen, over all the lines. Returns one HTML string per line.
     Words wait in grey, then turn dark and jump when they are spoken. Signs alone (· — =) follow the word before them. */
  function lines(list, times, v) {
    let i = 0;
    return list.map(line => {
      const out = []; let buf = null, first = 0, run = [];
      const flush = () => { if (!run.length) return; const h = run.map(r => r.h).join(' ');          // «LiPo 2S»: several Latin words stay left to right
        (buf || out).push(run.length > 1 && run.some(r => /\p{Script=Latin}/u.test(r.s)) ? `<bdi dir="ltr">${h}</bdi>` : h); run = [] };
      for (let s of line.split(/\s+/).filter(Boolean)) {
        if (s[0] === '*') { flush(); buf = []; first = i; s = s.slice(1) }
        const end = s.endsWith('*'); if (end) s = s.slice(0, -1);
        const w = times[isWord(s) ? i++ : Math.max(0, i - 1)], d = v - w[0] + .05, j = d > 0 && isWord(s) ? Math.sin(Math.PI * cl(d / .32)) : 0;
        const span = x => `<span style="display:inline-block;opacity:${(.35 + .65 * cl(d / .1)).toFixed(3)};transform:translateY(${(-.18 * j).toFixed(3)}em) scale(${(1 + .08 * j).toFixed(3)})">${esc(x)}</span>`;
        const [, core, sign] = s.match(/^(.*?)([!?؟،؛.:…]*)$/u);                                               // «2S!»: the sign stays outside the Latin run
        if (core && isLatin(core)) { run.push({s: core, h: span(core)}); if (sign) { flush(); const o = buf || out; o[o.length - 1] += span(sign) } } else { flush(); (buf || out).push(span(s)) }
        if (end) { flush(); const a = times[first][0], b = times[i - 1][1];
          out.push(`<mark style="color:inherit;border-radius:.2em;padding:0 .18em;background:linear-gradient(#ffd400,#ffd400) no-repeat right/${(ease((v - a + .08) / Math.min(.45, b - a)) * 100).toFixed(1)}% 100%">${buf.join(' ')}</mark>`); buf = null }
      }
      flush(); return out.join(' ');
    });
  }
  /* The soft music: 120 BPM, beats at 0.2 + 0.5 n seconds. pulse = small jump on each beat; punch = bigger one at each cut; sway = degrees. */
  const pulse = t => Math.exp(-9 * ((t + 99.8) % .5));
  const punch = v => 1 - ease(v / .3), sway = (k, v) => (k % 2 ? 1 : -1) * 4 * (1 - ease(v / .35));
  return {cl, ease, pop, esc, lines, pulse, punch, sway};
})();
