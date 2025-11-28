// script.js - sends raw JSON array to backend and renders styled cards
const API = 'http://127.0.0.1:8000/api/tasks/analyze/'; // change if backend hosted elsewhere

let tasks = [];

const $ = id => document.getElementById(id);

$('addBtn').addEventListener('click', () => {
  const t = {
    title: $('title').value.trim() || 'Untitled',
    due_date: $('due_date').value || null,
    importance: parseInt($('importance').value || '1'),
    estimated_hours: parseInt($('estimated_hours').value || '1'),
    dependencies: ($('dependencies').value || '').split(',').map(s => s.trim()).filter(Boolean)
  };
  tasks.push(t);
  alert('Task added!');
  // clear inputs
  $('title').value=''; $('due_date').value=''; $('importance').value=''; $('estimated_hours').value=''; $('dependencies').value='';
});

$('analyzeBtn').addEventListener('click', async () => {
  let payload = [];
  const jsonText = $('jsonInput').value.trim();
  if (jsonText) {
    try {
      payload = JSON.parse(jsonText);
      if (!Array.isArray(payload)) { alert('JSON must be an array of tasks'); return; }
    } catch (e) { alert('Invalid JSON: ' + e.message); return; }
  } else {
    if (tasks.length === 0) { alert('Add some tasks or paste sample JSON'); return; }
    payload = tasks;
  }

  // include strategy in body as optional (backend not using it by default, but kept for future)
  const strategy = $('strategy').value;

  try {
    const res = await fetch(API, {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify(payload)
    });
    if (!res.ok) {
      const t = await res.text();
      alert('Server returned error: ' + res.status + '\\n' + t);
      return;
    }
    const data = await res.json();
    renderResults(data);
  } catch (err) {
    console.error(err);
    alert('Error communicating with backend (CORS / server may be down). Check console.');
  }
});

function renderResults(list) {
  const area = $('resultsArea');
  area.innerHTML = '';
  if (!Array.isArray(list) || list.length === 0) {
    area.innerHTML = '<p>No results returned.</p>';
    return;
  }
  list.forEach((task, i) => {
    const card = document.createElement('div');
    card.className = 'card';
    const titleHTML = `<h3><span class="rank">${i+1}.</span> ${escapeHtml(task.title || 'Untitled')} — <small>score: ${escapeHtml(String(task.score || '0'))}</small></h3>`;
    const meta = `<div class="meta">due: ${escapeHtml(task.due_date||'—')} | importance: ${escapeHtml(String(task.importance||''))} | est_hours: ${escapeHtml(String(task.estimated_hours||''))}</div>`;
    const explain = `<div class="explain">Why: ${escapeHtml(task.explanation || '')}</div>`;
    const jsonBlock = `<pre class="json-block">${escapeHtml(JSON.stringify(task, null, 2))}</pre>`;
    card.innerHTML = titleHTML + meta + explain + jsonBlock;
    area.appendChild(card);
  });
}

// tiny helper to avoid simple XSS
function escapeHtml(s) {
  return String(s)
    .replaceAll('&','&amp;')
    .replaceAll('<','&lt;')
    .replaceAll('>','&gt;');
}
