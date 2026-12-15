// Text-slide kit. Body attributes: data-t top line, data-n "1 / 5",
// data-b "fact|Fact" (cover badge), data-logo ("" or "top-c"), data-sw (Swipe).
(async () => {
  const b = document.body, d = b.dataset;
  const add = (tag, cls, html = '') => { const e = document.createElement(tag); e.className = cls; e.innerHTML = html; b.append(e); return e; };
  ['r1', 'r2', 'r3', 'r4'].forEach((c) => add('i', 'r ' + c));
  if (d.b) { const [t, l] = d.b.split('|'); add('div', 'bdg ' + t, l); }
  add('div', 'top', `<span>${d.t}</span><span>${d.n}</span>`);
  if ('sw' in d) add('div', 'sw', 'Swipe');
  add('div', 'hl', '<i></i><b></b><i></i>');
  if ('logo' in d) {
    const g = add('img', 'lg ' + d.logo);
    g.alt = 'Talaash Heritage logo';
    g.src = 'https://talaash-heritage.pages.dev/assets/img/logo-badge.png';
    await g.decode();
  }
  const f = '"Tiro Devanagari Sanskrit"';
  const got = await Promise.all([document.fonts.load('80px ' + f, b.textContent), document.fonts.load('italic 40px ' + f, b.textContent)]);
  if (got.some((x) => !x.length)) throw new Error('font did not load');
  b.classList.add('ready');
})();
