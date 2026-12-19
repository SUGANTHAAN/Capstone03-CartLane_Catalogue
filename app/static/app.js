let page = 1;
const $ = (id) => document.getElementById(id);
async function load() {
  const r = await fetch(`/products?q=${encodeURIComponent($('q').value)}&category=${$('cat').value}&page=${page}&size=20`);
  const d = await r.json();
  $('grid').innerHTML = d.items.map(p => `<div class="card"><b>${p.name}</b><div class="price">₹${p.price}</div>
    <div class="muted">${p.category} · ${p.sku} · stock ${p.stock}</div></div>`).join('') || '<p>No products</p>';
  $('pg').textContent = page; $('next').disabled = !d.nextPage; $('prev').disabled = page === 1;
}
async function foot() {
  const v = await (await fetch('/version')).json();
  $('foot').textContent = `build ${v.git_sha} · ${v.cloud} · ${v.region} · served by ${v.served_by}`;
}
$('q').oninput = () => { page = 1; load(); }; $('cat').onchange = () => { page = 1; load(); };
$('next').onclick = () => { page++; load(); }; $('prev').onclick = () => { page--; load(); };
load(); foot();
