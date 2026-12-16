/* HôteParfait — comportements communs (menu, en-tête, apparitions, formulaire) */
(function () {
  var doc = document.documentElement;

  // En-tête : fond « verre » au défilement
  var top = document.querySelector(".top");
  function onScroll() { if (top) top.classList.toggle("scrolled", window.scrollY > 12); }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Menu mobile
  var burger = document.querySelector(".burger");
  var nav = document.getElementById("nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) { nav.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) { nav.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); burger.focus(); }
    });
  }

  // Apparition des blocs au défilement
  var items = document.querySelectorAll(".rv");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  // Formule présélectionnée depuis un lien (?formule=premium)
  var form = document.getElementById("devis");
  if (form) {
    var want = new URLSearchParams(location.search).get("formule");
    var map = { parfaite: "Formule Parfaite", premium: "Formule Prémium", "sur-mesure": "Formule Sur-Mesure" };
    if (want && map[want]) form.elements.formule.value = map[want];

    var msg = form.querySelector(".msg");
    var btn = form.querySelector("button[type=submit]");
    form.addEventListener("submit", async function (e) {
      e.preventDefault();
      if (btn.disabled) return;
      if (!form.reportValidity()) return;
      var d = form.elements;
      btn.disabled = true;
      var label = btn.innerHTML;
      btn.textContent = "Envoi en cours…";
      msg.className = "msg";
      var body = {
        access_key: "2c1d71d1-317c-4416-b7ce-2e613f0e1f7a",
        subject: "Demande de devis — " + (d.name.value || "Nouveau contact"),
        from_name: "Site HôteParfait",
        name: d.name.value,
        email: d.email.value,
        "Formule souhaitée": d.formule.value || "À déterminer",
        "Ville / type de bien": d.city.value || "—",
        message: d.message.value,
        "Page": location.pathname
      };
      if (d.botcheck.checked) body.botcheck = true;
      try {
        var r = await fetch("https://api.web3forms.com/submit", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(body)
        });
        var res = await r.json();
        if (res.success) {
          form.reset();
          msg.className = "msg ok";
          msg.textContent = "Merci ! Votre demande est bien envoyée. Nous vous répondons sous 24 h.";
        } else { throw new Error(res.message || "Erreur"); }
      } catch (err) {
        msg.className = "msg err";
        msg.textContent = "L'envoi n'a pas fonctionné. Réessayez, ou appelez-nous au 06 66 93 68 60.";
      }
      btn.disabled = false;
      btn.innerHTML = label;
    });
  }
})();
