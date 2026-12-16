/* Common UI helpers and IST clock updater for OPD SUTRA */

function updateIstClock() {
  const els = document.querySelectorAll("[data-ist-clock]");
  if (!els.length) return;
  const now = new Date();
  const formatted = new Intl.DateTimeFormat("en-IN", {
    timeZone: "Asia/Kolkata",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hour12: true,
  }).format(now);
  els.forEach((el) => {
    el.textContent = formatted + " IST";
  });
}

function showAppToast(message, isError = false) {
  let container = document.getElementById("opdToastHost");
  if (!container) {
    container = document.createElement("div");
    container.id = "opdToastHost";
    container.className = "position-fixed bottom-0 end-0 p-3";
    container.style.zIndex = "1080";
    document.body.appendChild(container);
  }
  const el = document.createElement("div");
  el.className = `alert ${isError ? "alert-danger" : "alert-success"} shadow-sm mb-2 py-2 px-3`;
  el.textContent = message;
  container.appendChild(el);
  setTimeout(() => el.remove(), 3500);
}

setInterval(updateIstClock, 1000);
document.addEventListener("DOMContentLoaded", updateIstClock);
