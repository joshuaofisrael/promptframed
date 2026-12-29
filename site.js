(function () {
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var el = document.getElementById(btn.getAttribute("data-copy"));
      if (!el) return;
      var text = el.innerText.replace(/\u00a0/g, " ").replace(/\n$/, "");
      var previous = btn.textContent;
      btn.textContent = "Copied";
      window.setTimeout(function () { btn.textContent = previous; }, 1600);
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).catch(function () { copyFallback(text); });
      } else {
        copyFallback(text);
      }
    });
  });

  var form = document.querySelector("[data-mailto]");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var name = document.getElementById("name").value.trim();
      var email = document.getElementById("email").value.trim();
      var message = document.getElementById("message").value.trim();
      var subject = encodeURIComponent("Prompt Framed — " + name);
      var body = encodeURIComponent(message + "\n\nFrom: " + name + " <" + email + ">");
      window.location.href = "mailto:" + form.getAttribute("data-mailto") + "?subject=" + subject + "&body=" + body;
    });
  }

  function focusHashTarget() {
    var id = decodeURIComponent((window.location.hash || "").slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    document.querySelectorAll(".is-target").forEach(function (n) { n.classList.remove("is-target"); });
    el.classList.add("is-target");
    el.scrollIntoView({ block: "start" });
  }
  window.addEventListener("hashchange", focusHashTarget);
  window.addEventListener("load", focusHashTarget);

  function copyFallback(text) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.left = "-9999px";
    document.body.appendChild(area);
    area.select();
    try { document.execCommand("copy"); } catch (err) {}
    area.remove();
  }
})();
