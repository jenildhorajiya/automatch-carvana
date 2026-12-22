const $ = (id) => document.getElementById(id);
const money = (n) => new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(n);
const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
let priority = 'fuel';
let currentPrompt = '';
$('price').addEventListener('input', (e) => { $('priceLabel').textContent = money(Number(e.target.value)); });
document.querySelectorAll('.priority').forEach(button => button.addEventListener('click', () => {
  priority = button.dataset.value;
  document.querySelectorAll('.priority').forEach(b => b.classList.toggle('selected', b === button));
}));
document.querySelectorAll('.tab').forEach(button => button.addEventListener('click', () => {
  document.querySelectorAll('.tab').forEach(tab => tab.classList.toggle('active', tab === button));
  $('resultsView').hidden = button.dataset.tab !== 'results';
  $('engineeringView').hidden = button.dataset.tab !== 'engineering';
}));
$('copyPrompt').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(currentPrompt); $('copyPrompt').textContent = 'Copied!'; }
  catch (e) { $('copyPrompt').textContent = 'Copy unavailable'; }
});
function options() {
  return {
    max_price: Number($('price').value), body: $('body').value, min_mpg: Number($('mpg').value),
    priority, down_payment: Number($('down').value), apr: Number($('apr').value),
    months: Number($('months').value), notes: $('notes').value
  };
}
function renderCard(car, index) {
  const reasons = car.reasons.map(reason => `<span>${escapeHtml(reason)}</span>`).join('');
  return `<article class="car-card">
    <div class="car-top"><span class="car-id">${index === 0 ? 'BEST FIT · ' : ''}${escapeHtml(car.id)}</span><span class="fit">${car.fit_score}/100 fit</span></div>
    <h4>${escapeHtml(`${car.year} ${car.make} ${car.model}`)}</h4>
    <div class="car-sub">${escapeHtml(car.body)} &nbsp;·&nbsp; ${new Intl.NumberFormat().format(car.mileage)} mi</div>
    <div class="car-visual" style="--carcolor:${escapeHtml(car.accent)}"><span>${escapeHtml(car.glyph)}</span></div>
    <div class="details-grid"><div><small>Example price</small><strong>${money(car.price)}</strong></div><div><small>Est. / month</small><strong>$${car.monthly_payment.toFixed(0)} <b>/mo</b></strong></div><div><small>Fuel economy</small><strong>${car.mpg} <b>mpg</b></strong></div><div><small>Cargo</small><strong>${car.cargo_cuft} <b>cu ft</b></strong></div></div>
    <div class="reason-tags">${reasons}</div>
  </article>`;
}
function renderTrace(trace, mode) {
  $('traceCount').textContent = mode === 'ai' ? `${trace.length} live function calls` : 'No model calls in preview';
  if (!trace || trace.length === 0) {
    $('trace').textContent = 'No LLM tool calls were made. Set OPENAI_API_KEY in .env and run again to inspect the real function-call trace.';
    return;
  }
  $('trace').innerHTML = trace.map(t => `<div class="trace-step"><strong>${t.step.toString().padStart(2, '0')} · ${escapeHtml(t.tool)}</strong><code>INPUT  ${escapeHtml(JSON.stringify(t.arguments))}</code><code>OUTPUT ${escapeHtml(JSON.stringify(t.result, null, 2))}</code></div>`).join('');
}
function render(data) {
  $('modeTag').innerHTML = data.mode === 'ai' ? '<span class="mode-tag mode-ai">● Live AI + tools</span>' : '<span class="mode-tag mode-preview">● Rules-only preview</span>';
  $('agentLabel').textContent = data.mode === 'ai' ? 'Model-generated explanation' : 'Not AI-generated';
  $('explanation').textContent = data.explanation;
  $('matchCount').textContent = `${data.matches} matches found${data.matches > 5 ? ' · showing top 5' : ''}`;
  $('cards').innerHTML = data.vehicles.length ? data.vehicles.map(renderCard).join('') : '<div class="empty-state">No sample vehicles meet every filter. Adjust the price, body style, or MPG and try again.</div>';
  $('error').hidden = !data.error;
  $('error').textContent = data.error || '';
  renderTrace(data.trace, data.mode);
}
async function run(event) {
  if (event) event.preventDefault();
  $('analyze').disabled = true; $('btnText').textContent = 'Analyzing preferences…';
  try {
    const response = await fetch('/api/analyze', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(options()) });
    if (!response.ok) {
      const data = await response.json();
      throw Error(data.detail?.map?.(d => d.msg).join('; ') || `Request failed (${response.status})`);
    }
    render(await response.json());
  } catch (error) {
    $('error').hidden = false; $('error').textContent = `Unable to analyze: ${error.message}`;
  } finally { $('analyze').disabled = false; $('btnText').textContent = 'Explore my matches'; }
}
$('searchForm').addEventListener('submit', run);
fetch('/api/prompt').then(r => r.json()).then(data => { currentPrompt = data.system_prompt; $('promptText').textContent = currentPrompt; }).catch(() => { $('promptText').textContent = 'Prompt unavailable.'; });
run();
