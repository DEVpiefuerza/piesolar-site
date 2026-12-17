// Solar quote review: prompt builder
{
  const $ = id => document.getElementById(id);
  const form = $('rv'), out = $('prompt');
  const KEY = 'pie-review-1';

  try { const s = JSON.parse(localStorage.getItem(KEY) || '{}');
    for (const [k, v] of Object.entries(s)) {
      if (k === 'docs') form.querySelectorAll('[name=docs]').forEach(c => c.checked = v.includes(c.value));
      else { const e = $(k); if (!e) continue; if (e.type === 'checkbox') e.checked = v; else e.value = v; }
    } } catch (e) {}

  const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];

  function build() {
    const docs = [...form.querySelectorAll('[name=docs]:checked')].map(c => c.value);
    const pay = $('pay').value, util = $('util').value, bat = $('bat').value, signed = $('signed').value;
    const kwh = parseFloat($('kwh').value), bill = parseFloat($('bill').value);
    const senior = $('senior').checked, worry = $('worry').value.trim(), lang = $('lang').value;
    const days = senior ? '5 business days (I am 65 or older)' : '3 business days';
    const L = [];

    L.push(`I'm a homeowner in California reviewing a residential solar offer before I commit. I'm not a solar expert. Act as an independent, skeptical reviewer who is on my side, and explain things in plain language.`);
    L.push('');
    L.push(`I've attached ${docs.length ? list(docs) : 'the documents I was given'}. Payment: ${pay}. Utility: ${util}. Battery included: ${bat}.` +
      (kwh ? ` My usage over the last 12 months was about ${kwh.toLocaleString('en-US')} kWh.` : '') +
      (bill ? ` My average electric bill is about $${bill.toLocaleString('en-US')} a month.` : ''));
    L.push('');
    L.push('Ground rules: Use only what is in the attached documents. If a number or term is not in them, write "not stated" instead of guessing. Give the page number for each figure you quote. Show your math.');
    L.push('');
    L.push('Please work through these steps in order:');
    L.push('');
    L.push('1. SUMMARY TABLE. Company name and CSLB license number, salesperson name, system size in kW DC, panel brand/model/quantity, inverter brand/model, battery brand/model and kWh (if any), total cash price, price per watt (cash price divided by watts), estimated first-year production in kWh' + (kwh ? ', and the percent of my yearly usage it covers.' : '.'));
    if (pay !== 'cash') {
      L.push('');
      L.push('2. FINANCING. Amount financed, term, APR, monthly payment, total of all payments over the full term, and the difference between the cash price and the amount financed (this can reveal a dealer fee). Flag any payment that increases later, including loans that expect a lump-sum paydown around 18 months. For a lease or PPA: the yearly escalator percentage, the total I would pay over the full term, buyout options, who owns the system, who receives any tax credits, and what happens if I sell the house.');
    } else {
      L.push('');
      L.push('2. PAYMENT TERMS. The payment schedule: how much is due before installation, at installation, and after the system passes inspection and gets permission to operate. Flag anything that asks for most of the money before the work is done.');
    }
    L.push('');
    L.push(`3. CHECK THE SAVINGS MATH. What utility rate increase per year does it assume? Does it value power sent to the grid using California's current Net Billing Tariff (NEM 3.0), which credits exports at much lower "avoided cost" rates, or the older NEM 2.0 near-retail rates? Does it count a 30% federal tax credit? The federal residential clean energy credit (Section 25D) ended for systems installed after December 31, 2025, so a customer-owned system installed in 2026 or later should not count it; flag it if it does. Then recompute a simple payback in years using only numbers from the documents, and say whether the company's estimate looks realistic.`);
    L.push('');
    L.push(`4. RED FLAGS. Check for each of these and say yes/no with the page: a deadline or "today only" price; claims of free solar, a government program, or being with the utility; guaranteed savings versus estimates; whether there is a production guarantee and what it pays; whether the CSLB "Solar Energy System Disclosure Document" is on the first page with the total cost; whether the California Solar Consumer Protection Guide was included; whether a notice of my right to cancel within ${days} is included; any lien or UCC fixture filing on my home; length of the workmanship warranty, roof-leak warranty, panel and inverter warranties; who handles permits, inspection and utility permission to operate; any fees for monitoring, removal or reinstallation.`);
    L.push('');
    L.push('5. WHAT IS MISSING. List anything I should get in writing before signing that is not in these documents.');
    L.push('');
    L.push('6. QUESTIONS TO ASK. Write 10 specific questions for the salesperson based on what you found, most important first.');
    L.push('');
    L.push('7. BOTTOM LINE. One short paragraph: what looks fair, what looks off, and what would need to change for this to be a reasonable deal. Do not tell me to sign or not sign; help me decide.');
    if (signed !== 'no') {
      L.push('');
      L.push(signed === 'recent'
        ? `I have already signed. Find the date I signed and tell me whether I am still within the ${days} right to cancel, the last day to cancel, and exactly how the contract says to cancel in writing.`
        : `I have already signed and work has started. Tell me what the contract says about cancelling now, what I may owe, and what my options are. If anything looks unlawful, tell me to contact the California Contractors State License Board rather than giving legal advice.`);
    }
    if (worry) { L.push(''); L.push('Something that is bothering me: ' + worry); }
    L.push('');
    L.push(`Write your answer in ${lang}. Use short sections with the headings above.`);
    out.textContent = L.join('\n');

    const s = { docs, pay, util, bat, signed, kwh: $('kwh').value, bill: $('bill').value, senior, worry, lang };
    try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {}
  }
  form.addEventListener('input', build);
  form.addEventListener('change', build);
  build();
}
