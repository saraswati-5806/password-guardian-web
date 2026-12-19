const chars = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*";

document.getElementById("checkBtn").addEventListener("click", () => {
  const val = document.getElementById("pwd").value || "";
  const pool = /[A-Z]/.test(val) ? 62 : /[0-9!@#$%^&*]/.test(val) ? 46 : 26;
  const entropy = val ? (val.length * Math.log2(pool)).toFixed(1) : "0";
  const score = Math.min(100, Math.round(Number(entropy) / 2));
  document.getElementById("status").textContent = `Score: ${score}/100 | Entropy: ${entropy} bits`;
});

document.getElementById("genBtn").addEventListener("click", () => {
  const buf = new Uint32Array(34);
  crypto.getRandomValues(buf);
  let out = "";
  for (let i = 0; i < buf.length; i++) out += chars[buf[i] % chars.length];
  document.getElementById("genOut").value = out;
});
