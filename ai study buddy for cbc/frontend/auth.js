const API_BASE = "http://127.0.0.1:5000";

document.addEventListener("DOMContentLoaded", () => {
  const loginBtn = document.getElementById("loginBtn");
  const registerBtn = document.getElementById("registerBtn");

  if (loginBtn) {
    loginBtn.addEventListener("click", async () => {
      const username = document.getElementById("loginUsername").value;
      const password = document.getElementById("loginPassword").value;
      const msg = document.getElementById("loginMsg");

      const res = await fetch(API_BASE + "/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password })
      });

      const data = await res.json();
      if (res.ok) {
        msg.style.color = "green";
        msg.textContent = "Login successful!";
        setTimeout(() => (window.location.href = "index.html"), 1000);
      } else {
        msg.textContent = data.error;
      }
    });
  }

  if (registerBtn) {
    registerBtn.addEventListener("click", async () => {
      const username = document.getElementById("regUsername").value;
      const email = document.getElementById("regEmail").value;
      const password = document.getElementById("regPassword").value;
      const msg = document.getElementById("registerMsg");

      const res = await fetch(API_BASE + "/api/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, email, password })
      });

      const data = await res.json();
      if (res.ok) {
        msg.style.color = "green";
        msg.textContent = "Registered!";
        setTimeout(() => (window.location.href = "login.html"), 1000);
      } else {
        msg.textContent = data.error;
      }
    });
  }
});
