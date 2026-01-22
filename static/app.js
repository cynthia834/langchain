async function postQuestion(q){
  const status = document.getElementById('status');
  status.textContent = 'Asking...';
  try{
    const resp = await fetch('/chat', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({question: q})
    });
    const data = await resp.json();
    if(!data.ok){
      status.textContent = "No answer found or error: " + (data.message || data.error || JSON.stringify(data));
      document.getElementById('result').classList.add('hidden');
      return;
    }
    document.getElementById('answer').textContent = data.answer || '';
    const meta = `Confidence: ${data.confidence_score || 0} | note: ${data.note || ''}`;
    document.getElementById('meta').textContent = meta;
    const sList = document.getElementById('sources');
    sList.innerHTML = '';
    for(const s of (data.sources||[])){
      const li = document.createElement('li'); li.textContent = s; sList.appendChild(li);
    }
    const ex = document.getElementById('excerpts');
    ex.innerHTML = '';
    for(const e of (data.excerpts||[])){
      const p = document.createElement('p'); p.textContent = e; ex.appendChild(p);
    }
    document.getElementById('result').classList.remove('hidden');
    status.textContent = 'Done';
  } catch (err){
    status.textContent = 'Request failed: ' + err;
    document.getElementById('result').classList.add('hidden');
  }
}

document.getElementById('qform').addEventListener('submit', (ev) => {
  ev.preventDefault();
  const q = document.getElementById('question').value.trim();
  if(!q) return;
  postQuestion(q);
});

document.getElementById('clear').addEventListener('click', () => {
  document.getElementById('question').value = '';
  document.getElementById('result').classList.add('hidden');
  document.getElementById('status').textContent = 'Cleared';
});