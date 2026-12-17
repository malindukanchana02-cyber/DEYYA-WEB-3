fetch('games.json')
  .then(r => r.json())
  .then(data => {
    if (data.freeGames) renderFreeGames(data.freeGames);
    if (data.news) renderNews(data.news);
    if (data.deals) renderDeals(data.deals);
  });

function renderFreeGames(games) {
  const el = document.getElementById('free-games-grid');
  if (!el) return;
  el.innerHTML = games.map(g => `
    <div class="game-card">
      <img src="${g.image}" alt="${g.title}">
      <h3>${g.title}</h3>
      <span>${g.store} - ${g.price}</span>
      <p>Ends: ${g.end}</p>
    </div>
  `).join('');
}

function renderNews(news) {
  const el = document.getElementById('news-grid');
  if (!el) return;
  el.innerHTML = news.map(n => `
    <article class="news-card">
      ${n.image ? `<img src="${n.image}">` : ''}
      <span>${n.source} - ${n.date}</span>
      <h3>${n.title}</h3>
      <p>${n.desc}</p>
      <a href="${n.link}" target="_blank">Read More</a>
    </article>
  `).join('');
}

function renderDeals(deals) {
  const el = document.getElementById('deals-grid');
  if (!el) return;
  el.innerHTML = deals.map(d => `
    <div class="game-card">
      <img src="${d.image}" alt="${d.title}">
      <h3>${d.title}</h3>
      <span>${d.discount}</span>
      <p><s>${d.oldPrice}</s> <b>${d.price}</b></p>
      <button onclick="buyGame('${d.title}', '${d.price}')">Buy Now</button>
    </div>
  `).join('');
}

async function buyGame(title, price) {
  const wa = prompt("Enter WhatsApp Number:");
  if (!wa) return;
  const method = prompt("Payment Method: PayHere / KOKO / Bank");
  const ref = prompt("Enter Payment Ref No:");
  const res = await fetch('/confirm_payment', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({game: title, method, customer_whatsapp: wa, ref})
  });
  const data = await res.json();
  alert(data.key ? `Your Key: ${data.key}` : data.error);
}
