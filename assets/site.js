// Pie Solar — shared page behaviour
{
  // mobile menu
  const btn = document.querySelector('.menu'), nav = document.querySelector('.nav');
  if (btn && nav) btn.addEventListener('click', () => { const o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', o); });

  // footer year
  const y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();

  // copy buttons: <button data-copy="#id">
  document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const el = document.querySelector(b.dataset.copy); if (!el) return;
    const old = b.textContent;
    try { await navigator.clipboard.writeText(el.textContent); b.textContent = 'Copied!'; }
    catch (e) { const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = 'Press Ctrl+C to copy'; }
    setTimeout(() => b.textContent = old, 2200);
  }));
}
