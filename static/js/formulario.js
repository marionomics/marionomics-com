/* Formulario de suscripción a Notifuse (el mismo código que usa la portada de marionomics.com).
   Cada formulario dice a qué lista va con data-lista="ID_DE_LA_LISTA".
   Al suscribirse, la página salta a #done y muestra la sección "¡Listo!". */
(function () {
  if (window.__nfInit) return; window.__nfInit = true;
  var NOTIFUSE = "https://tangerine-puma.pikapod.net", WORKSPACE = "marionomics";

  function mostrarListo() {
    var listo = location.hash === "#done";
    document.body.classList.toggle("is-done", listo);
    if (listo) window.scrollTo(0, 0);
  }
  window.addEventListener("hashchange", mostrarListo);
  document.addEventListener("DOMContentLoaded", mostrarListo);

  document.addEventListener("submit", function (e) {
    var f = e.target && e.target.closest ? e.target.closest("form.nf-form") : null;
    if (!f) return;
    e.preventDefault();
    var msg = f.querySelector(".nf-msg"), btn = f.querySelector("button"), label = btn.textContent;
    if (f.querySelector("[name=website]").value) return; // trampa para bots
    var email = f.querySelector("[name=email]").value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { msg.textContent = "Revisa tu correo, parece que tiene un error."; return; }
    btn.disabled = true; btn.textContent = "Un momento…"; msg.textContent = "";
    fetch(NOTIFUSE + "/subscribe", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ workspace_id: WORKSPACE, list_ids: [f.dataset.lista],
        contact: { email: email, timezone: Intl.DateTimeFormat().resolvedOptions().timeZone } })
    }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) throw d; }); })
      .then(function () { f.reset(); location.hash = "done"; })
      .catch(function (err) { msg.textContent = "Algo falló: " + ((err && err.error) || "intenta de nuevo"); })
      .finally(function () { btn.disabled = false; btn.textContent = label; });
  }, true);
})();
