const tocLinks = [...document.querySelectorAll(".project-toc a[href^='#']")];
const headings = tocLinks.map((link) => document.getElementById(link.hash.slice(1)));

if (headings.length && headings.every(Boolean)) {
  let pendingFrame = false;

  function updateCurrent() {
    pendingFrame = false;
    const readingLine = window.innerHeight * 0.25;
    const position = headings.findLastIndex((heading) => heading.getBoundingClientRect().top <= readingLine);
    const active = tocLinks[Math.max(position, 0)];
    for (const link of tocLinks) {
      if (link === active) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
  }

  function scheduleUpdate() {
    if (pendingFrame) return;
    pendingFrame = true;
    requestAnimationFrame(updateCurrent);
  }

  window.addEventListener("scroll", scheduleUpdate, { passive: true });
  window.addEventListener("resize", scheduleUpdate);
  window.addEventListener("hashchange", scheduleUpdate);
  updateCurrent();
}
