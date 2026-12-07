const figures = Array.from(document.querySelectorAll(".prose img"))
  .map((image) => ({ image, link: image.closest("a[href]") }))
  .filter(({ link }) => link);

if (figures.length && typeof HTMLDialogElement !== "undefined" && HTMLDialogElement.prototype.showModal) {
  const dialog = document.createElement("dialog");
  dialog.className = "lightbox";
  dialog.setAttribute("aria-label", "Ảnh phóng to");

  const closeButton = document.createElement("button");
  closeButton.type = "button";
  closeButton.className = "btn btn-ghost";
  closeButton.setAttribute("aria-label", "Đóng");
  closeButton.textContent = "×";

  const zoomButton = document.createElement("button");
  zoomButton.type = "button";
  zoomButton.className = "btn btn-ghost";
  zoomButton.textContent = "Kích thước gốc";
  zoomButton.setAttribute("aria-pressed", "false");

  const actions = document.createElement("div");
  actions.className = "lightbox-actions";

  function navigationButton(label, offset) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "btn btn-ghost";
    button.textContent = label;
    button.addEventListener("click", () => showImage(current + offset));
    return button;
  }

  if (figures.length > 1) {
    actions.append(navigationButton("Ảnh trước", -1), navigationButton("Ảnh sau", 1));
  }
  actions.append(zoomButton, closeButton);

  const viewport = document.createElement("div");
  viewport.className = "lightbox-view";
  viewport.tabIndex = 0;

  const preview = document.createElement("img");
  viewport.append(preview);
  const caption = document.createElement("p");
  caption.className = "lightbox-caption";
  caption.setAttribute("aria-live", "polite");
  dialog.append(actions, viewport, caption);
  document.body.append(dialog);

  let opener;
  let current = 0;

  function showImage(index) {
    current = (index + figures.length) % figures.length;
    const { image, link } = figures[current];
    preview.src = link.href;
    preview.alt = image.alt;
    caption.textContent = image.closest("figure")?.querySelector("figcaption")?.textContent.trim() || image.alt;
    viewport.classList.remove("is-zoomed");
    zoomButton.setAttribute("aria-pressed", "false");
    viewport.scrollTo(0, 0);
  }

  figures.forEach(({ link }, index) => {
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      showImage(index);
      dialog.showModal();
      closeButton.focus();
    });
  });

  zoomButton.addEventListener("click", () => {
    const zoomed = viewport.classList.toggle("is-zoomed");
    zoomButton.setAttribute("aria-pressed", String(zoomed));
  });
  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("keydown", (event) => {
    if (figures.length < 2 || event.altKey || event.ctrlKey || event.metaKey) return;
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
