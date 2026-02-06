const btn = document.getElementById("btn");
const q = document.getElementById("q");
const results = document.getElementById("results");
const statusEl = document.getElementById("status");

btn.addEventListener("click", async () => {
  const question = q.value.trim();
  results.innerHTML = "";
  statusEl.textContent = "";

  if (!question) return;

  try {
    btn.disabled = true;
    statusEl.textContent = "Duke kërkuar...";

    const res = await fetch("http://127.0.0.1:8000/search", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question })
    });

    if (!res.ok) {
      statusEl.textContent = "Gabim: nuk u mor përgjigje nga serveri.";
      return;
    }

    const data = await res.json();
    const list = data.results || [];

    if (list.length === 1) {
  statusEl.textContent = "U gjet neni i kërkuar.";
} else {
  statusEl.textContent = `U gjetën ${list.length} nene.`;
}


    list.forEach((item, i) => {
      const div = document.createElement("div");
      div.className = "result";
      div.innerHTML = `
        <h3>${i + 1}. Neni ${item.neni}</h3>
        <pre>${item.text}</pre>
      `;
      results.appendChild(div);
    });

  } catch (err) {
    statusEl.textContent = "Gabim: serveri nuk u arrit. A është ndezur backend-i?";
  } finally {
    btn.disabled = false;
  }
});
