// Retain query strings and section links when following an old .html address.
// The HTML refresh and ordinary link also work without JavaScript.
const redirectTarget = document.getElementById('redirect-target');
if (redirectTarget) {
  const destination = new URL(redirectTarget.href);
  destination.search = window.location.search;
  destination.hash = window.location.hash;
  window.location.replace(destination.href);
}
