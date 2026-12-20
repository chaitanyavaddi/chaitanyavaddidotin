(() => {
  // Hero stack logo rotator: a clipped vertical reel that slides through the core stack
  const rotator = document.querySelector("[data-stack-rotator]");
  const track = rotator && rotator.querySelector("[data-stack-track]");
  if (rotator && track) {
    const logos = Array.from(track.querySelectorAll("[data-stack-logo]"));
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (logos.length > 1) {
      const firstClone = logos[0].cloneNode(true);
      firstClone.setAttribute("aria-hidden", "true");
      track.appendChild(firstClone);
      let index = 0;
      // Step by the exact visible height so neighbouring logos never peek in
      const step = () => rotator.clientHeight;
      const allLogos = Array.from(track.querySelectorAll("[data-stack-logo]"));
      const sizeLogos = () => allLogos.forEach((el) => { el.style.height = step() + "px"; });
      sizeLogos();
      window.addEventListener("resize", () => {
        sizeLogos();
        track.classList.add("no-anim");
        track.style.transform = "translateY(-" + index * step() + "px)";
        void track.offsetHeight;
        track.classList.remove("no-anim");
      });
      if (!reduceMotion) window.setInterval(() => {
        index += 1;
        track.style.transform = "translateY(-" + index * step() + "px)";
        if (index === logos.length) {
          window.setTimeout(() => {
            track.classList.add("no-anim");
            track.style.transform = "translateY(0px)";
            index = 0;
            void track.offsetHeight;
            track.classList.remove("no-anim");
          }, reduceMotion ? 0 : 680);
        }
      }, 2300);
    }
  }

  // Solid header background once the page is scrolled
  const header = document.querySelector(".site-header");
  if (header) {
    const syncHeader = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
    syncHeader();
    window.addEventListener("scroll", syncHeader, { passive: true });
  }

  // GA4 conversion click tracking
  document.addEventListener("click", (e) => {
    const target = e.target;
    if (!(target instanceof Element)) return;
    const a = target.closest("a[href]");
    if (!a || typeof window.gtag !== "function") return;
    const href = a.getAttribute("href") || "";
    if (href.includes("cal.com/chaitanyavaddi")) {
      window.gtag("event", "book_call_click", {
        link_url: href,
        link_text: (a.textContent || "").trim().slice(0, 80)
      });
    } else if (href.startsWith("mailto:")) {
      window.gtag("event", "email_click", {
        link_url: href,
        link_text: (a.textContent || "").trim().slice(0, 80)
      });
    }
  });

  // Mobile menu toggle
  const menuBtn = document.querySelector("[data-menu-btn]");
  const drawer = document.querySelector("[data-mobile-drawer]");
  if (menuBtn && drawer) {
    menuBtn.addEventListener("click", () => {
      const isOpen = drawer.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(isOpen));
    });
  }

  // Hero interactive showcase tabs + Screenshot/Video mode toggle
  const tabs = document.querySelectorAll("[data-showcase-tab]");
  const panels = document.querySelectorAll("[data-showcase-panel]");
  const modeBtns = document.querySelectorAll("[data-showcase-mode]");
  const urlBar = document.querySelector("[data-browser-url]");
  const liveLink = document.querySelector("[data-browser-live]");
  const captionBar = document.querySelector("[data-showcase-caption]");
  let currentMode = "screen";

  function pauseAllVideos() {
    document.querySelectorAll("[data-showcase-panel] video").forEach((v) => {
      try { v.pause(); } catch (_) {}
    });
  }

  function applyModeToActivePanel() {
    const activePanel = document.querySelector("[data-showcase-panel].active");
    if (!activePanel) return;
    const imgWrap = activePanel.querySelector("[data-mode-screen]");
    const vidWrap = activePanel.querySelector("[data-mode-video]");
    const vid = activePanel.querySelector("video");
    if (currentMode === "video") {
      if (imgWrap) imgWrap.classList.add("hidden");
      if (vidWrap) vidWrap.classList.remove("hidden");
    } else {
      pauseAllVideos();
      if (vidWrap) vidWrap.classList.add("hidden");
      if (imgWrap) imgWrap.classList.remove("hidden");
    }
    if (vid && currentMode === "video") {
      vid.play().catch(() => {});
    }
  }

  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const id = tab.getAttribute("data-showcase-tab");
      pauseAllVideos();
      tabs.forEach((t) => {
        const active = t === tab;
        t.classList.toggle("active", active);
        t.setAttribute("aria-selected", String(active));
      });
      panels.forEach((p) => {
        p.classList.toggle("active", p.getAttribute("data-showcase-panel") === id);
      });
      if (urlBar) urlBar.textContent = tab.getAttribute("data-url-label") || "chaitanyavaddi.com";
      if (liveLink) {
        const href = tab.getAttribute("data-live-url");
        if (href) {
          liveLink.href = href;
          liveLink.classList.remove("hidden");
        } else {
          liveLink.classList.add("hidden");
        }
      }
      if (captionBar) {
        const strong = tab.getAttribute("data-caption-title") || "";
        const desc = tab.getAttribute("data-caption-desc") || "";
        captionBar.innerHTML = "<strong>" + strong + "</strong> " + desc;
      }
      applyModeToActivePanel();
    });
  });

  modeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      currentMode = btn.getAttribute("data-showcase-mode") || "screen";
      modeBtns.forEach((b) => b.classList.toggle("active", b === btn));
      applyModeToActivePanel();
    });
  });

  document.querySelectorAll("[data-play-demo]").forEach((btn) => {
    btn.addEventListener("click", () => {
      currentMode = "video";
      modeBtns.forEach((b) => b.classList.toggle("active", b.getAttribute("data-showcase-mode") === "video"));
      applyModeToActivePanel();
    });
  });

  // Interactive process steps
  const stepItems = document.querySelectorAll("[data-step-item]");
  stepItems.forEach((item) => {
    item.addEventListener("click", () => {
      stepItems.forEach((s) => s.classList.toggle("active", s === item));
    });
  });

  // Diagram lightbox
  const lightbox = document.querySelector("[data-lightbox]");
  const lightboxImg = document.querySelector("[data-lightbox-img]");
  const lightboxClose = document.querySelector("[data-lightbox-close]");
  if (lightbox && lightboxImg) {
    document.querySelectorAll("[data-zoom-src]").forEach((el) => {
      el.addEventListener("click", () => {
        lightboxImg.src = el.getAttribute("data-zoom-src");
        lightboxImg.alt = el.getAttribute("data-zoom-alt") || "Diagram";
        lightbox.classList.add("open");
      });
    });
    const close = () => lightbox.classList.remove("open");
    if (lightboxClose) lightboxClose.addEventListener("click", close);
    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) close();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") close();
    });
  }
})();
