(() => {
  const nav = document.querySelector(".navigation");
  const menu = document.querySelector(".menu-toggle");
  const language = document.querySelector("[data-language-link]");
  const navigationLinks = [...nav.querySelectorAll("a")];
  const sections = navigationLinks.map(link => document.querySelector(link.hash));
  const filters = document.querySelector(".paper-filters");
  const publications = [...document.querySelectorAll(".paper")];
  document.documentElement.classList.add("enhanced");

  function setMenu(open) {
    menu.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("is-open", open);
  }
  menu.addEventListener("click", () => setMenu(menu.getAttribute("aria-expanded") === "false"));
  nav.addEventListener("click", () => setMenu(false));
  document.addEventListener("click", event => {
    if (!event.target.closest(".site-header")) setMenu(false);
  });
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      menu.focus();
    }
  });
  window.matchMedia("(max-width: 730px)").addEventListener("change", () => setMenu(false));

  filters.addEventListener("click", event => {
    const selected = event.target.closest("[data-filter]");
    if (!selected) return;
    for (const button of filters.querySelectorAll("button")) {
      button.setAttribute("aria-pressed", String(button === selected));
    }
    for (const paper of publications) {
      paper.hidden = selected.dataset.filter !== "all" && paper.dataset.area !== selected.dataset.filter;
    }
    scheduleNavigationUpdate();
  });

  const alternateFile = language.getAttribute("href");
  let pending = false;
  function updateNavigation() {
    pending = false;
    const threshold = document.querySelector(".site-header").offsetHeight + 35;
    let current = 0;
    for (let i = 1; i < sections.length; i++) {
      if (sections[i].getBoundingClientRect().top <= threshold) current = i;
    }
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) {
      current = sections.length - 1;
    }
    navigationLinks.forEach((link, i) => {
      if (i === current) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    });
    language.setAttribute("href", alternateFile + (current ? navigationLinks[current].hash : ""));
  }
  function scheduleNavigationUpdate() {
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(updateNavigation);
  }
  window.addEventListener("scroll", scheduleNavigationUpdate, { passive: true });
  window.addEventListener("resize", scheduleNavigationUpdate);
  window.addEventListener("load", scheduleNavigationUpdate);
  window.addEventListener("pageshow", scheduleNavigationUpdate);
  updateNavigation();
})();
