const figures = document.querySelectorAll(".prose figure a[href]");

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
  actions.append(zoomButton, closeButton);

  const viewport = document.createElement("div");
  viewport.className = "lightbox-view";
  viewport.tabIndex = 0;

  const preview = document.createElement("img");
  viewport.append(preview);
  dialog.append(actions, viewport);
  document.body.append(dialog);

  let opener;
  figures.forEach((link) => {
    const image = link.querySelector("img");
    if (!image) return;
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      preview.src = link.href;
      preview.alt = image.alt;
      dialog.showModal();
      closeButton.focus();
    });
  });

  zoomButton.addEventListener("click", () => {
    const zoomed = viewport.classList.toggle("is-zoomed");
    zoomButton.setAttribute("aria-pressed", String(zoomed));
  });
  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    viewport.classList.remove("is-zoomed");
    zoomButton.setAttribute("aria-pressed", "false");
    preview.removeAttribute("src");
    opener?.focus();
  });
}
