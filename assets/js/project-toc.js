const tocLinks = Array.from(document.querySelectorAll(".project-toc a[href^='#']"));
const sectionsByAnchor = new Map();

for (const link of tocLinks) {
  const heading = document.getElementById(link.hash.slice(1));
  if (heading) sectionsByAnchor.set(link.hash, heading.closest(".article-section"));
}

if (sectionsByAnchor.size && "IntersectionObserver" in window) {
  const sections = [...sectionsByAnchor];
  let activeAnchor;
  let observer;

  function highlight(anchor) {
    if (!sectionsByAnchor.has(anchor) || activeAnchor === anchor) return;
    activeAnchor = anchor;
    for (const link of tocLinks) {
      if (link.hash === anchor) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    }
  }

  function observeReadingLine() {
    observer?.disconnect();
    const readingLine = Math.floor(window.innerHeight * 0.25);
    const belowLine = window.innerHeight - readingLine - 1;
    observer = new IntersectionObserver(() => {
      const visible = sections.findLast(([, section]) => section.getBoundingClientRect().top <= readingLine + 1);
      highlight((visible ?? sections[0])[0]);
    }, { rootMargin: `-${readingLine}px 0px -${belowLine}px 0px` });
    for (const [, section] of sections) observer.observe(section);
  }

  observeReadingLine();
  window.addEventListener("resize", observeReadingLine);
  window.addEventListener("hashchange", () => highlight(location.hash));
  highlight(location.hash || sections[0][0]);
}
