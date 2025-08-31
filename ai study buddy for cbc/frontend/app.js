const API_BASE = "http://127.0.0.1:5000";

async function fetchFlashcards() {
  const res = await fetch(API_BASE + "/api/flashcards");
  return res.json();
}

function makeCardElement(card) {
  const wrap = document.createElement("div");
  wrap.className = "card-wrap";
  const cardEl = document.createElement("div");
  cardEl.className = "card";

  const front = document.createElement("div");
  front.className = "face front";
  front.innerHTML = `<strong>${card.title}</strong><p>${card.front}</p>`;

  const back = document.createElement("div");
  back.className = "face back";
  back.innerHTML = `<p>${card.back}</p>`;

  cardEl.appendChild(front);
  cardEl.appendChild(back);
  wrap.appendChild(cardEl);

  wrap.addEventListener("click", () => cardEl.classList.toggle("flip"));
  return wrap;
}

async function render() {
  const grid = document.getElementById("cardsGrid");
  const cards = await fetchFlashcards();
  grid.innerHTML = "";
  cards.forEach(c => grid.appendChild(makeCardElement(c)));
}

document.getElementById("addBtn").addEventListener("click", async () => {
  const title = document.getElementById("newTitle").value;
  const front = document.getElementById("newFront").value;
  const back = document.getElementById("newBack").value;

  await fetch(API_BASE + "/api/flashcards", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, front, back })
  });
  render();
});

document.getElementById("askBtn").addEventListener("click", async () => {
  const q = document.getElementById("questionInput").value;
  const resultEl = document.getElementById("aiResult");
  resultEl.textContent = "Thinking...";

  const res = await fetch(API_BASE + "/api/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question: q })
  });
  const data = await res.json();
  resultEl.textContent = JSON.stringify(data.result, null, 2);
});

render();
