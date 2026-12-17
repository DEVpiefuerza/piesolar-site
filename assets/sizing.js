// Solar sizing calculator
{
  const $ = id => document.getElementById(id);
  const fmt = (n, d = 0) => n.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  const ADD = { ev: 3500, hp: 2000, pool: 1500 };
  const KEY = 'pie-sizing-1';

  // restore inputs
  try { const s = JSON.parse(localStorage.getItem(KEY) || '{}');
    for (const [k, v] of Object.entries(s)) { const e = $(k); if (!e) continue; if (e.type === 'checkbox') e.checked = v; else e.value = v; } } catch (e) {}

  function calc() {
    const mode = $('mode').value;
    let use = parseFloat($('use').value) || 0;
    if (mode === 'month') use *= 12;
    let extra = 0; for (const k in ADD) if ($(k).checked) extra += ADD[k];
    const total = use + extra;
    const pf = parseFloat($('pf').value) || 1600;
    const off = (parseFloat($('off').value) || 100) / 100;
    const pw = parseFloat($('pw').value) || 430;

    const needKw = total * off / pf;
    const panels = needKw > 0 ? Math.ceil(needKw * 1000 / pw) : 0;
    const kw = panels * pw / 1000;
    const prod = kw * pf;

    $('kw').textContent = kw ? fmt(kw, 2) : '–';
    $('np').textContent = panels ? fmt(panels) : '–';
    $('prod').textContent = prod ? fmt(Math.round(prod / 10) * 10) : '–';
    $('sum').textContent = total
      ? `To cover ${Math.round(off * 100)}% of about ${fmt(total)} kWh a year${extra ? ` (including ${fmt(extra)} kWh of planned additions)` : ''}, you'd need about ${fmt(needKw, 1)} kW. With ${fmt(pw)} W panels that rounds up to ${panels} panels.`
      : 'Enter your yearly usage to see an estimate.';

    const price = parseFloat($('price').value) || 0;
    const qkw = parseFloat($('qkw').value) || kw;
    $('quote').hidden = !(price && qkw);
    if (price && qkw) {
      const ppw = price / (qkw * 1000);
      $('ppw').textContent = '$' + fmt(ppw, 2);
      const cov = total ? qkw * pf / total : 0;
      $('qcov').textContent = cov ? fmt(cov * 100) + '%' : '–';
      let note = `$${fmt(price)} ÷ ${fmt(qkw * 1000)} watts. Use this number to compare quotes side by side; the lower one is the better price for the same quality of equipment and warranty.`;
      if (cov > 1.15) note += ' This quote is sized well above your usage. Under net billing, extra power sent to the grid earns little; ask why it is this big.';
      else if (cov && cov < 0.7) note += ' This quote covers well under your usage. That can be fine on a budget, but ask what it assumes about your bill afterwards.';
      $('qnote').textContent = note;
    }
    const s = {}; for (const id of ['use', 'mode', 'ev', 'hp', 'pool', 'region', 'pf', 'off', 'pw', 'price', 'qkw']) { const e = $(id); s[id] = e.type === 'checkbox' ? e.checked : e.value; }
    try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {}
  }

  $('region').addEventListener('change', () => { if ($('region').value !== 'custom') $('pf').value = $('region').value; else $('pf').focus(); calc(); });
  $('pf').addEventListener('input', () => { $('region').value = [...$('region').options].some(o => o.value === $('pf').value) ? $('pf').value : 'custom'; });
  $('mode').addEventListener('change', () => {
    const u = $('use'); const v = parseFloat(u.value) || 0;
    if ($('mode').value === 'month' && v > 3000) u.value = Math.round(v / 12);
    else if ($('mode').value === 'year' && v && v < 3000) u.value = Math.round(v * 12);
    u.nextElementSibling.textContent = $('mode').value === 'month' ? 'kWh per month (average)' : 'kWh per year';
    calc();
  });
  $('calc').addEventListener('input', calc);
  $('calc').addEventListener('change', calc);
  if ($('mode').value === 'month') $('use').nextElementSibling.textContent = 'kWh per month (average)';
  calc();
}
