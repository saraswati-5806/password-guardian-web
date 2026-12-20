const pwdInput = document.getElementById("pwdInput");
const toggleBtn = document.getElementById("toggleBtn");
const analyzeBtn = document.getElementById("analyzeBtn");
const resultBox = document.getElementById("resultBox");
const genLen = document.getElementById("genLen");
const genLenLabel = document.getElementById("genLenLabel");
const genOutput = document.getElementById("genOutput");

toggleBtn.addEventListener("click", () => {
  const isPwd = pwdInput.type === "password";
  pwdInput.type = isPwd ? "text" : "password";
  toggleBtn.textContent = isPwd ? "Hide" : "Show";
});

genLen.addEventListener("input", () => {
  genLenLabel.textContent = genLen.value;
});

async function loadHistory() {
  const res = await fetch("/api/history");
  const rows = await res.json();
  const tbody = document.getElementById("historyBody");
  if (!rows.length) {
    tbody.innerHTML = '<tr><td colspan="6">No checks logged yet.</td></tr>';
    return;
  }
  tbody.innerHTML = rows.map(r => `
    <tr>
      <td>${r.id}</td>
      <td>${r.checked_at}</td>
      <td>${r.length}</td>
      <td>${r.score}/100</td>
      <td><strong>${r.rating}</strong></td>
      <td>${r.entropy_bits} bits</td>
    </tr>
  `).join("");
}

analyzeBtn.addEventListener("click", async () => {
  const password = pwdInput.value;
  if (!password) return alert("Please enter a password first.");
  const res = await fetch("/api/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ password }),
  });
  const data = await res.json();
  if (data.error) return alert(data.error);

  resultBox.classList.remove("hidden");
  document.getElementById("scoreVal").textContent = `${data.score}/100`;
  document.getElementById("ratingBadge").textContent = data.rating;
  document.getElementById("entropyVal").textContent = `${data.entropy_bits} bits`;
  document.getElementById("lenVal").textContent = data.length;

  const bar = document.getElementById("barFill");
  bar.style.width = `${data.score}%`;
  bar.style.background =
    data.score >= 80 ? "#22c55e" :
    data.score >= 60 ? "#38bdf8" :
    data.score >= 40 ? "#f59e0b" : "#ef4444";

  document.getElementById("tipsList").innerHTML = data.tips.map(t => `<li>${t}</li>`).join("");
  loadHistory();
});

document.getElementById("genBtn").addEventListener("click", () => {
  let pool = "";
  if (document.getElementById("optUpper").checked) pool += "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
  if (document.getElementById("optLower").checked) pool += "abcdefghijklmnopqrstuvwxyz";
  if (document.getElementById("optDigit").checked) pool += "0123456789";
  if (document.getElementById("optSpecial").checked) pool += "!@#$%^&*()-_=+[]{}?";
  if (!pool) return alert("Select at least one character set.");

  const len = parseInt(genLen.value, 10);
  const arr = new Uint32Array(len);
  window.crypto.getRandomValues(arr);
  let out = "";
  for (let i = 0; i < len; i++) out += pool[arr[i] % pool.length];
  genOutput.value = out;
});

document.getElementById("copyBtn").addEventListener("click", () => {
  if (!genOutput.value) return;
  navigator.clipboard.writeText(genOutput.value);
  alert("Generated password copied to clipboard!");
});

loadHistory();