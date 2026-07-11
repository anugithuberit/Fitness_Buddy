/**
 * Fitness Buddy — Main Application JavaScript
 * Utilities and global handlers used across all pages.
 */

"use strict";

// ── Toast notification helper ──────────────────────────────────────────────
function showToast(message, type = "info", duration = 3500) {
  const container = getOrCreateToastContainer();
  const id        = "toast-" + Date.now();
  const iconMap   = { success: "check-circle-fill", danger: "exclamation-triangle-fill", warning: "exclamation-circle-fill", info: "info-circle-fill" };
  const icon      = iconMap[type] || "info-circle-fill";

  const el = document.createElement("div");
  el.id        = id;
  el.className = `toast align-items-center text-bg-${type} border-0 show`;
  el.role      = "alert";
  el.innerHTML = `
    <div class="d-flex">
      <div class="toast-body d-flex align-items-center gap-2">
        <i class="bi bi-${icon}"></i>${message}
      </div>
      <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
    </div>`;
  container.appendChild(el);

  setTimeout(() => {
    el.classList.remove("show");
    setTimeout(() => el.remove(), 300);
  }, duration);
}

function getOrCreateToastContainer() {
  let c = document.getElementById("toastContainer");
  if (!c) {
    c = document.createElement("div");
    c.id        = "toastContainer";
    c.className = "toast-container position-fixed bottom-0 end-0 p-3";
    c.style.zIndex = "9999";
    document.body.appendChild(c);
  }
  return c;
}

// ── Generic API POST helper ────────────────────────────────────────────────
async function apiPost(endpoint, data = {}) {
  try {
    const res = await fetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    console.error(`apiPost ${endpoint}:`, err);
    return { status: "error", message: err.message };
  }
}

// ── Generic API GET helper ─────────────────────────────────────────────────
async function apiGet(endpoint) {
  try {
    const res = await fetch(endpoint);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    console.error(`apiGet ${endpoint}:`, err);
    return { status: "error", message: err.message };
  }
}

// ── Copy to clipboard ──────────────────────────────────────────────────────
function copyToClipboard(text) {
  navigator.clipboard.writeText(text)
    .then(() => showToast("Copied to clipboard!", "success", 2000))
    .catch(() => showToast("Could not copy.", "warning"));
}

// ── Format number with commas ──────────────────────────────────────────────
function formatNumber(n) {
  return Number(n).toLocaleString("en-IN");
}

// ── Debounce ───────────────────────────────────────────────────────────────
function debounce(fn, wait = 300) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), wait);
  };
}

// ── Active nav link highlight ──────────────────────────────────────────────
document.addEventListener("DOMContentLoaded", () => {
  const path = window.location.pathname;

  // Highlight active nav
  document.querySelectorAll(".fb-nav-link").forEach(link => {
    const href = link.getAttribute("href");
    if (href && path.startsWith(href) && href !== "/") {
      link.classList.add("active");
    } else if (href === "/" && path === "/") {
      link.classList.add("active");
    }
  });

  // Sync dark mode on load
  const saved = localStorage.getItem("fb-theme");
  if (saved) {
    document.documentElement.setAttribute("data-bs-theme", saved);
    const icon = document.getElementById("darkIcon");
    if (icon) icon.className = saved === "dark" ? "bi bi-sun-fill" : "bi bi-moon-stars-fill";
  }

  // Bootstrap tooltips
  document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
    new bootstrap.Tooltip(el);
  });

  // Auto-dismiss alerts after 5s
  document.querySelectorAll(".alert.alert-dismissible").forEach(alert => {
    setTimeout(() => {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      bsAlert?.close();
    }, 5000);
  });
});

// ── Smooth scroll to anchor ────────────────────────────────────────────────
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener("click", e => {
    const target = document.querySelector(anchor.getAttribute("href"));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });
});
