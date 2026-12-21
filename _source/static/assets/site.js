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

  // Module de réservation : retire le squelette de chargement une fois chargé
  var bf = document.querySelector(".bframe iframe");
  if (bf) {
    var done = function () { bf.closest(".bframe").classList.add("loaded"); };
    bf.addEventListener("load", done);
    setTimeout(done, 8000);
  }

  // Sommaire des services : surligne le service visible
  var navLinks = document.querySelectorAll(".svcnav a");
  if (navLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    navLinks.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { navLinks.forEach(function (a) { a.classList.remove("on"); }); var a = byId[e.target.id]; if (a) a.classList.add("on"); }
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    document.querySelectorAll(".scard").forEach(function (c) { so.observe(c); });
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

  // Formulaire de devis : validation au fil de la saisie, résumé des erreurs, envoi Web3Forms
  var form = document.getElementById("devis");
  if (form) {
    var want = new URLSearchParams(location.search).get("formule");
    var map = { parfaite: "Formule Parfaite", premium: "Formule Prémium", "sur-mesure": "Formule Sur-Mesure" };
    if (want && map[want]) form.elements.formule.value = map[want];
    var projets = { conciergerie: 0, vente: 1, estimation: 2 };
    var pj = new URLSearchParams(location.search).get("projet");
    if (pj && projets[pj] !== undefined) form.elements.projet.selectedIndex = projets[pj];
    var fF = document.getElementById("fld-formule");
    function syncProjet() { if (fF) fF.hidden = form.elements.projet.selectedIndex !== 0; }
    form.elements.projet.addEventListener("change", syncProjet); syncProjet();

    var rules = {
      name: function (v) { return v.trim().length >= 2 ? "" : "Indiquez votre nom."; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? "" : (v.trim() ? "Cette adresse e-mail ne semble pas valide (ex. vous@email.com)." : "Indiquez votre adresse e-mail."); },
      message: function (v) { return v.trim().length >= 5 ? "" : "Décrivez votre projet en quelques mots."; }
    };
    function check(name, show) {
      var el = form.elements[name], err = document.getElementById("e-" + name);
      var m = rules[name](el.value);
      if (show || el.dataset.touched) {
        el.setAttribute("aria-invalid", m ? "true" : "false");
        err.textContent = m;
      }
      return m;
    }
    Object.keys(rules).forEach(function (n) {
      var el = form.elements[n];
      el.addEventListener("blur", function () { if (el.value) el.dataset.touched = "1"; check(n); });
      el.addEventListener("input", function () { if (el.dataset.touched) check(n); });
    });

    var sum = form.querySelector(".sum"), msg = form.querySelector(".msg"), btn = form.querySelector("button[type=submit]");
    form.addEventListener("submit", async function (e) {
      e.preventDefault();
      if (btn.disabled) return;
      var errors = [];
      Object.keys(rules).forEach(function (n) { form.elements[n].dataset.touched = "1"; var m = check(n, true); if (m) errors.push([n, m]); });
      if (errors.length) {
        var ul = sum.querySelector("ul"); ul.innerHTML = "";
        errors.forEach(function (x) {
          var li = document.createElement("li"), a = document.createElement("a");
          a.href = "#f-" + x[0]; a.textContent = x[1];
          a.addEventListener("click", function (ev) { ev.preventDefault(); form.elements[x[0]].focus(); });
          li.appendChild(a); ul.appendChild(li);
        });
        sum.hidden = false; sum.focus();
        return;
      }
      sum.hidden = true;
      var d = form.elements;
      btn.disabled = true; btn.classList.add("loading");
      var lbl = btn.querySelector(".lbl"), old = lbl.textContent;
      lbl.textContent = "Envoi en cours…";
      msg.className = "msg";
      var body = {
        access_key: "2c1d71d1-317c-4416-b7ce-2e613f0e1f7a",
        subject: d.projet.value + " — " + d.name.value.trim(),
        from_name: "Site HôteParfait",
        name: d.name.value.trim(),
        email: d.email.value.trim(),
        "Projet": d.projet.value,
        "Formule souhaitée": d.projet.selectedIndex === 0 ? (d.formule.value || "À déterminer") : "—",
        "Ville / type de bien": d.city.value.trim() || "—",
        message: d.message.value.trim(),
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
        if (!res.success) throw new Error(res.message || "Erreur");
        form.reset();
        Object.keys(rules).forEach(function (n) { delete form.elements[n].dataset.touched; form.elements[n].removeAttribute("aria-invalid"); });
        hpConvert("form");
        msg.className = "msg ok";
        msg.textContent = "Merci ! Votre demande est bien envoyée. Nous vous répondons sous 24 h.";
        setTimeout(function () { location.href = "/merci/"; }, 700);
      } catch (err) {
        msg.className = "msg err";
        msg.textContent = "L’envoi n’a pas fonctionné. Réessayez, ou appelez-nous au 06 66 93 68 60.";
      }
      btn.disabled = false; btn.classList.remove("loading"); lbl.textContent = old;
    });
  }
})();

/* ===== Google Ads : bandeau cookies (CNIL) + conversions ===== */
(function () {
  var A = window.HP_ADS;
  window.hpConvert = function (k) {
    if (A && A[k] && window.hpAdsOn) gtag("event", "conversion", { send_to: A[k] });
  };
  if (!A || !A.id) return;
  var KEY = "hp-consent", SIX_MOIS = 182 * 864e5;
  function read() { try { var c = JSON.parse(localStorage.getItem(KEY)); return c && Date.now() - c.t < SIX_MOIS ? c.v : null; } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify({ v: v, t: Date.now() })); } catch (e) {} }
  function load() {
    if (window.hpAdsOn) return;
    window.hpAdsOn = true;
    gtag("consent", "update", { ad_storage: "granted", ad_user_data: "granted", ad_personalization: "granted", analytics_storage: "granted" });
    var s = document.createElement("script"); s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(A.id);
    document.head.appendChild(s);
    gtag("js", new Date()); gtag("config", A.id);
  }
  var bar;
  function close() { if (bar) { bar.remove(); bar = null; } }
  function show() {
    if (bar) return;
    bar = document.createElement("div");
    bar.className = "ckb"; bar.setAttribute("role", "dialog"); bar.setAttribute("aria-label", "Cookies");
    bar.innerHTML = '<p><b>Cookies</b> Nous utilisons des cookies Google Ads pour mesurer l’efficacité de nos publicités, uniquement avec votre accord. Vous pouvez changer d’avis à tout moment via « Gérer les cookies » en bas de page. <a href="/politique-de-confidentialite/#cookies">En savoir plus</a></p>' +
      '<div class="ckbtn"><button type="button" data-ck="denied">Tout refuser</button><button type="button" data-ck="granted">Tout accepter</button></div>';
    document.body.appendChild(bar);
    bar.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-ck");
      if (!v) return;
      save(v); close();
      if (v === "granted") load();
      else if (window.hpAdsOn) location.reload();
    });
  }
  var c = read();
  if (c === "granted") load(); else if (!c) show();
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href^='tel:'],a[href*='wa.me'],[data-cookies]");
    if (!a) return;
    if (a.hasAttribute("data-cookies")) { show(); return; }
    hpConvert(a.href.indexOf("tel:") === 0 ? "phone" : "whatsapp");
  });
})();

/* ===== Téléphone : listes des formules repliées (4 premiers éléments) ===== */
(function () {
  document.querySelectorAll(".plan .checks").forEach(function (ul, i) {
    var n = ul.children.length;
    if (n <= 4) return;
    ul.classList.add("clip");
    if (!ul.id) ul.id = "plan-list-" + i;
    var b = document.createElement("button");
    b.type = "button"; b.className = "more-btn";
    b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-controls", ul.id);
    var label = "Voir tout ce qui est inclus (" + n + ")";
    b.textContent = label;
    b.addEventListener("click", function () {
      var open = ul.classList.toggle("clip") === false;
      b.setAttribute("aria-expanded", open ? "true" : "false");
      b.textContent = open ? "Réduire la liste" : label;
    });
    ul.parentNode.insertBefore(b, ul.nextSibling);
  });
})();
