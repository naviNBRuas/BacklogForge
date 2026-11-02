// Delete confirmations. Inline onsubmit handlers are blocked by the
// Content-Security-Policy (default-src 'self'), so they live here instead.
document.addEventListener("submit", function (event) {
  var message = event.target.getAttribute("data-confirm");
  if (message && !window.confirm(message)) {
    event.preventDefault();
  }
});
