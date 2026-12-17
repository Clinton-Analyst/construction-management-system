document.addEventListener("DOMContentLoaded", () => {
  const sidebar = document.getElementById("appSidebar");
  const openButton = document.querySelector("[data-sidebar-open]");
  const backdrop = document.querySelector(".sidebar-backdrop");
  if (!sidebar || !openButton || !backdrop) return;

  const closeButton = sidebar.querySelector(".sidebar-close");
  const setOpen = (open, restoreFocus = false) => {
    sidebar.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    backdrop.hidden = !open;
    openButton.setAttribute("aria-expanded", String(open));
    if (open) closeButton?.focus();
    else if (restoreFocus) openButton.focus();
  };

  openButton.addEventListener("click", () => setOpen(true));
  document.querySelectorAll("[data-sidebar-close]").forEach((button) => {
    button.addEventListener("click", () => setOpen(false, true));
  });
  sidebar.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setOpen(false));
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && sidebar.classList.contains("is-open")) {
      setOpen(false, true);
    }
  });
  window.matchMedia("(min-width: 992px)").addEventListener("change", (event) => {
    if (event.matches) setOpen(false);
  });
});
