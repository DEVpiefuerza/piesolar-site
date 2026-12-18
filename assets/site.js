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

  // home illustration: glow the part whose label is hovered or focused
  document.querySelectorAll('.art a.pin').forEach(a => {
    const t = document.getElementById(a.dataset.target); if (!t) return;
    const on = () => t.classList.add('on'), off = () => t.classList.remove('on');
    a.addEventListener('mouseenter', on); a.addEventListener('mouseleave', off);
    a.addEventListener('focus', on); a.addEventListener('blur', off);
  });

  // analytics: one-time notice + opt-out (see /privacy/)
  const KEY = 'pie-analytics';
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const set = v => { try { localStorage.setItem(KEY, v); } catch (e) {} };
  const apply = v => { window.clarity && window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: v === 'off' ? 'denied' : 'granted' }); };
  const state = document.getElementById('optstate');
  const show = () => { if (state) state.textContent = get() === 'off' ? 'You\u2019re anonymous in this browser: nothing is measured.' : 'You\u2019re helping: visits from this browser are counted.'; };
  document.getElementById('optout')?.addEventListener('click', () => { set('off'); apply('off'); show(); });
  document.getElementById('optin')?.addEventListener('click', () => { set('on'); apply('on'); show(); });
  show();
  if (!get() && !document.querySelector('iframe.tool')) {
    const bar = document.createElement('div');
    bar.className = 'cookiebar';
    bar.innerHTML = '<span><b>Help us make these tools better.</b> We look at which pages and tools people spend time on, never what you type, so we know what to improve. Rather stay anonymous? We respect that, and everything still works. <a href="/privacy/">How it works</a></span><button type="button" class="btn" data-v="on">Happy to help</button><button type="button" class="btn alt" data-v="off">Stay anonymous</button>';
    bar.addEventListener('click', e => { const v = e.target.dataset && e.target.dataset.v; if (!v) return; set(v); apply(v); bar.remove(); show(); });
    document.body.appendChild(bar);
  }
}
