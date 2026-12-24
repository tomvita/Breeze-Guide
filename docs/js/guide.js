// The start page's two questions. Without JavaScript every path is simply shown.
(function () {
  var box = document.querySelector(".chooser");
  if (!box) return;
  var pick = { where: null, what: null };
  var paths = document.querySelectorAll(".path");
  box.hidden = false;
  function show() {
    paths.forEach(function (p) {
      p.hidden = p.dataset.where !== pick.where || p.dataset.what !== pick.what;
    });
  }
  box.querySelectorAll("button").forEach(function (b) {
    b.addEventListener("click", function () {
      pick[b.dataset.q] = b.value;
      box.querySelectorAll('button[data-q="' + b.dataset.q + '"]').forEach(function (o) {
        o.setAttribute("aria-pressed", String(o === b));
      });
      show();
    });
  });
  show();
})();

// Screenshots are small on a phone: a tap opens the picture at full size.
document.querySelectorAll(".md-content article img").forEach(function (img) {
  if (img.closest("a")) return;
  var a = document.createElement("a");
  a.href = img.src;
  a.title = "Open the picture at full size";
  img.replaceWith(a);
  a.appendChild(img);
});
