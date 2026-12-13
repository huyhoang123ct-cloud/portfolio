const navSections = [...document.querySelectorAll(".site-nav a[href*='#']")]
  .map((link) => ({ link, section: document.getElementById(link.hash.slice(1)) }))
  .filter(({ section }) => section);

let navFrame = 0;

function updateNavCurrent() {
  navFrame = 0;
  const readingLine = window.innerHeight * 0.25;
  const atBottom = window.scrollY > 0
    && Math.ceil(window.scrollY + window.innerHeight) >= document.documentElement.scrollHeight;
  const active = atBottom ? navSections.at(-1) : navSections.findLast(
    ({ section }) => section.getBoundingClientRect().top <= readingLine,
  );

  for (const entry of navSections) {
    if (entry === active) entry.link.setAttribute("aria-current", "true");
    else entry.link.removeAttribute("aria-current");
  }
}

function scheduleNavUpdate() {
  if (!navFrame) navFrame = requestAnimationFrame(updateNavCurrent);
}

window.addEventListener("scroll", scheduleNavUpdate, { passive: true });
window.addEventListener("resize", scheduleNavUpdate);
window.addEventListener("hashchange", scheduleNavUpdate);
updateNavCurrent();
