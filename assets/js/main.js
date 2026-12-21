(() => {
  // Hero logo slots: three icon-only tiles inline in the headline, each cross-fading through its own logos
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-logo-slot]").forEach((slot) => {
    const logos = Array.from(slot.querySelectorAll(".slot-logo"));
    if (logos.length < 2 || reduceMotion) return;
    const interval = parseInt(slot.dataset.interval || "2600", 10);
    let index = Math.max(0, logos.findIndex((el) => el.classList.contains("is-active")));
    window.setInterval(() => {
      const current = logos[index];
      index = (index + 1) % logos.length;
      const next = logos[index];
      current.classList.remove("is-active");
      current.classList.add("is-exit");
      next.classList.remove("is-exit");
      next.classList.add("is-active");
      window.setTimeout(() => current.classList.remove("is-exit"), 700);
    }, interval);
  });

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

  // Miller product video: attach the MP4 only when the card nears the viewport,
  // so the multi-megabyte file never competes with the initial page load.
  const lazyVideos = document.querySelectorAll("video.work-card-video, video.case-hero-video");
  if (lazyVideos.length && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const startVideo = (video) => {
      if (video.dataset.loaded) return;
      video.dataset.loaded = "1";
      video.querySelectorAll("source[data-src]").forEach((src) => {
        src.src = src.dataset.src;
        src.removeAttribute("data-src");
      });
      video.load();
      const p = video.play();
      if (p && p.catch) p.catch(() => {});
    };
    const armVideos = () => {
      if (!("IntersectionObserver" in window)) {
        lazyVideos.forEach(startVideo);
        return;
      }
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            startVideo(entry.target);
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: "300px 0px" });
      lazyVideos.forEach((v) => io.observe(v));
    };
    if (document.readyState === "complete") armVideos();
    else window.addEventListener("load", armVideos, { once: true });
  }
})();
