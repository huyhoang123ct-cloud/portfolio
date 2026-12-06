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

  const preview = document.createElement("img");
  dialog.append(closeButton, preview);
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

  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    preview.removeAttribute("src");
    opener?.focus();
  });
}
