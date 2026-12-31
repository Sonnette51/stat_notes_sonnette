/* Reading progress bar + click-to-zoom image lightbox + search shortcut button */
(function () {
  function ensureProgressBar() {
    let bar = document.getElementById("stat-progress-bar");
    if (!bar) {
      bar = document.createElement("div");
      bar.id = "stat-progress-bar";
      document.body.appendChild(bar);
    }
    const update = () => {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      const pct = max > 0 ? Math.min(100, Math.max(0, (h.scrollTop / max) * 100)) : 0;
      bar.style.width = pct.toFixed(1) + "%";
    };
    window.removeEventListener("scroll", window.__statScrollHandler);
    window.__statScrollHandler = update;
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  function ensureLightbox() {
    let lb = document.getElementById("stat-lightbox");
    if (!lb) {
      lb = document.createElement("div");
      lb.id = "stat-lightbox";
      lb.innerHTML = '<img alt="" /><div class="lb-caption"></div>';
      lb.addEventListener("click", () => lb.classList.remove("open"));
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") lb.classList.remove("open");
      });
      document.body.appendChild(lb);
    }
    const lbImg = lb.querySelector("img");
    const lbCap = lb.querySelector(".lb-caption");

    document.querySelectorAll(".md-typeset img:not(.no-zoom)").forEach((img) => {
      if (img.dataset.lbBound) return;
      img.dataset.lbBound = "1";
      img.addEventListener("click", (e) => {
        e.stopPropagation();
        lbImg.src = img.currentSrc || img.src;
        lbCap.textContent = img.alt || "";
        lb.classList.add("open");
      });
    });
  }

  function bindSearchTrigger() {
    document.querySelectorAll("[data-open-search]").forEach((btn) => {
      if (btn.dataset.searchBound) return;
      btn.dataset.searchBound = "1";
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        const toggle = document.querySelector("label[for='__search']");
        if (toggle) toggle.click();
        const input = document.querySelector(".md-search__input");
        if (input) setTimeout(() => input.focus(), 80);
      });
    });
  }

  function init() {
    ensureProgressBar();
    ensureLightbox();
    bindSearchTrigger();
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
