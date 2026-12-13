const labelsNode = document.querySelector("#lightbox-labels");
const groups = new Map();
for (const image of document.querySelectorAll(".prose figure img")) {
  const link = image.closest("a[href]");
  if (!link) continue;
  const group = image.closest("[data-lightbox-group], .article-section") ?? link;
  if (!groups.has(group)) groups.set(group, []);
  groups.get(group).push({ image, link });
}

if (labelsNode && groups.size && typeof HTMLDialogElement !== "undefined" && HTMLDialogElement.prototype.showModal) {
  const labels = JSON.parse(labelsNode.textContent);
  const dialog = document.createElement("dialog");
  dialog.className = "lightbox";
  dialog.setAttribute("aria-label", labels.title);

  const closeButton = document.createElement("button");
  closeButton.type = "button";
  closeButton.className = "btn btn-secondary";
  closeButton.textContent = labels.close;

  const zoomButton = document.createElement("button");
  zoomButton.type = "button";
  zoomButton.className = "btn btn-secondary";
  zoomButton.textContent = labels.zoom;
  zoomButton.setAttribute("aria-pressed", "false");

  const actions = document.createElement("div");
  actions.className = "lightbox-actions";

  function navigationButton(label, offset) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "btn btn-secondary";
    button.textContent = label;
    button.addEventListener("click", () => showImage(current + offset));
    return button;
  }

  const previous = navigationButton(labels.previous, -1);
  const next = navigationButton(labels.next, 1);
  actions.append(previous, next);
  actions.append(zoomButton, closeButton);

  const viewport = document.createElement("div");
  viewport.className = "lightbox-view";
  viewport.tabIndex = 0;

  const preview = document.createElement("img");
  preview.alt = "";
  viewport.append(preview);
  const caption = document.createElement("p");
  caption.className = "lightbox-caption";
  caption.setAttribute("aria-live", "polite");
  dialog.append(actions, viewport, caption);
  document.body.append(dialog);

  let opener;
  let activeGroup;
  let current = 0;

  function setZoom(zoomed) {
    viewport.classList.toggle("is-zoomed", zoomed);
    zoomButton.setAttribute("aria-pressed", String(zoomed));
  }

  function showImage(index) {
    current = (index + activeGroup.length) % activeGroup.length;
    const { image, link } = activeGroup[current];
    preview.src = link.href;
    preview.alt = image.alt;
    caption.textContent = image.closest("figure")?.querySelector("figcaption")?.textContent.trim() || image.alt;
    viewport.scrollTo(0, 0);
  }

  for (const group of groups.values()) {
    group.forEach(({ link }, index) => {
      link.addEventListener("click", (event) => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        opener = link;
        activeGroup = group;
        previous.hidden = next.hidden = group.length < 2;
        setZoom(false);
        showImage(index);
        dialog.showModal();
        closeButton.focus();
      });
    });
  }

  zoomButton.addEventListener("click", () => {
    setZoom(!viewport.classList.contains("is-zoomed"));
    viewport.scrollTo(0, 0);
  });
  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("cancel", (event) => {
    event.preventDefault();
    dialog.close();
  });
  dialog.addEventListener("keydown", (event) => {
    if (event.key === "Tab") {
      const first = previous.hidden ? zoomButton : previous;
      const last = viewport;
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
      return;
    }
    if (activeGroup.length < 2 || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
    event.preventDefault();
    showImage(current + (event.key === "ArrowLeft" ? -1 : 1));
  });
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    preview.removeAttribute("src");
    opener?.focus();
  });
}
