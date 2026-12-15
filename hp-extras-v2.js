/* HôteParfait — ajouts hors build Next.js :
   bouton « Réserver » mis en avant, icônes Instagram / WhatsApp en couleur,
   boutons flottants Instagram / WhatsApp sur toutes les pages. */
(function () {
  var INSTAGRAM = "https://www.instagram.com/hoteparfait";
  var WHATSAPP = "https://wa.me/33666936860";

  var ICON_IG = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg>';
  var ICON_WA = '<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15l-1.3 4.7 4.8-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-2.8.7.7-2.8-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1-.2.2-.6.8-.8 1-.1.1-.3.2-.5.1-.7-.3-1.4-.6-2-1.3-.4-.5-.8-1-.9-1.3-.1-.2 0-.4.1-.5l.4-.4c.1-.1.2-.3.2-.4 0-.1 0-.3-.1-.4l-.7-1.7c-.2-.4-.4-.4-.5-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 1.9 0 1.1.8 2.2 1 2.4.1.2 1.6 2.5 4 3.4.5.2 1 .4 1.3.4.5.1 1 .1 1.3.1.4-.1 1.4-.6 1.6-1.1.2-.6.2-1 .1-1.1z"></path></svg>';

  var CSS = [
    /* Couleurs officielles des réseaux, partout où les icônes apparaissent */
    'a[aria-label="Instagram"]:not(.hp-fab){background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285aeb 90%)!important;color:#fff!important;border-color:transparent!important;transition:transform .2s,box-shadow .2s!important}',
    'a[aria-label="WhatsApp"]:not(.hp-fab){background:#25d366!important;color:#fff!important;border-color:transparent!important;transition:transform .2s,box-shadow .2s!important}',
    'a[aria-label="Instagram"]:not(.hp-fab):hover,a[aria-label="WhatsApp"]:not(.hp-fab):hover{transform:translateY(-2px) scale(1.06);box-shadow:0 8px 20px -6px rgba(0,0,0,.35)}',

    /* Bouton « Réserver » : pilule dorée, distincte des autres liens et du bouton « Devis gratuit » */
    'header a[href*="reserver"]{background:linear-gradient(135deg,#e3cf9c 0%,#c9ad74 45%,#a8894f 100%)!important;color:#172526!important;font-weight:600!important;letter-spacing:.02em;border-radius:9999px!important;box-shadow:0 6px 18px -8px rgba(168,137,79,.9),inset 0 1px 0 rgba(255,255,255,.45);display:inline-flex;align-items:center;gap:.4rem;transition:transform .2s,box-shadow .2s,filter .2s!important}',
    'header a[href*="reserver"]::before{content:"";width:15px;height:15px;flex:none;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27 fill=%27none%27 stroke=%27black%27 stroke-width=%272%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27%3E%3Crect x=%273%27 y=%274%27 width=%2718%27 height=%2718%27 rx=%272%27/%3E%3Cpath d=%27M16 2v4M8 2v4M3 10h18%27/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27 fill=%27none%27 stroke=%27black%27 stroke-width=%272%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27%3E%3Crect x=%273%27 y=%274%27 width=%2718%27 height=%2718%27 rx=%272%27/%3E%3Cpath d=%27M16 2v4M8 2v4M3 10h18%27/%3E%3C/svg%3E") center/contain no-repeat}',
    'header a[href*="reserver"]:hover{transform:translateY(-1px);filter:brightness(1.06);box-shadow:0 10px 24px -8px rgba(168,137,79,1),inset 0 1px 0 rgba(255,255,255,.5)}',
    'header ul.flex-col a[href*="reserver"]{display:flex;justify-content:center;margin-top:.25rem}',
    'footer a[href*="reserver"]{color:#b39a6e!important;font-weight:600}',

    /* Boutons flottants */
    '.hp-fabs{position:fixed;right:18px;bottom:18px;z-index:60;display:flex;flex-direction:column;align-items:center;gap:12px}',
    '.hp-fab{display:grid;place-items:center;border-radius:9999px;color:#fff;box-shadow:0 10px 28px -8px rgba(0,0,0,.45);transition:transform .2s,box-shadow .2s;position:relative}',
    '.hp-fab:hover{transform:scale(1.08)}',
    '.hp-fab-wa{width:58px;height:58px;background:#25d366}',
    '.hp-fab-wa::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:0 0 0 0 rgba(37,211,102,.55);animation:hp-pulse 2.4s infinite}',
    '.hp-fab-ig{width:48px;height:48px;background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285aeb 90%)}',
    '.hp-fab span{position:absolute;right:calc(100% + 10px);white-space:nowrap;background:#172526;color:#f8f4ee;font-size:.8rem;padding:.35rem .7rem;border-radius:9999px;opacity:0;pointer-events:none;transition:opacity .2s}',
    '.hp-fab:hover span{opacity:1}',
    '@keyframes hp-pulse{0%{box-shadow:0 0 0 0 rgba(37,211,102,.55)}70%{box-shadow:0 0 0 14px rgba(37,211,102,0)}100%{box-shadow:0 0 0 0 rgba(37,211,102,0)}}',
    '@media (max-width:640px){.hp-fabs{right:12px;bottom:12px;gap:10px}.hp-fab-wa{width:52px;height:52px}.hp-fab-ig{width:44px;height:44px}}',
    '@media (prefers-reduced-motion:reduce){.hp-fab-wa::after{animation:none}}'
  ].join("\n");

  // Lien vers la page FAQ dans le pied de page (navigation + liens légaux)
  // Attendre la fin de l'hydratation React avant de toucher au pied de page
  var faqReady = false;
  function armFaq() { setTimeout(function () { faqReady = true; addFaq(); }, 1200); }
  if (document.readyState === "complete") armFaq(); else window.addEventListener("load", armFaq);

  function addFaq() {
    if (!faqReady) return;
    var foot = document.querySelector("footer");
    if (!foot || foot.querySelector('a[href="/faq/"]')) return;
    var avis = foot.querySelector('nav a[href="#avis"], nav a[href="/#avis"]');
    if (avis) {
      var a = avis.cloneNode(false);
      a.setAttribute("href", "/faq/");
      a.textContent = "FAQ";
      avis.parentNode.insertBefore(a, avis.nextSibling);
    }
    var legal = foot.querySelector('a[href="/mentions-legales/"]');
    if (legal) {
      var b = legal.cloneNode(false);
      b.setAttribute("href", "/faq/");
      b.textContent = "Questions fréquentes";
      legal.parentNode.insertBefore(b, legal);
    }
  }

  function install() {
    addFaq();
    if (!document.getElementById("hp-extras-style")) {
      var st = document.createElement("style");
      st.id = "hp-extras-style";
      st.textContent = CSS;
      document.head.appendChild(st);
    }
    // Pas de boutons flottants sur la page Réserver (les boutons WhatsApp / Instagram sont déjà sous le module)
    if (!document.querySelector(".hp-fabs") && !document.querySelector(".page-nuit")) {
      var box = document.createElement("div");
      box.className = "hp-fabs";
      box.innerHTML =
        '<a class="hp-fab hp-fab-ig" href="' + INSTAGRAM + '" target="_blank" rel="noopener noreferrer" aria-label="Instagram">' + ICON_IG + '<span>Suivez-nous sur Instagram</span></a>' +
        '<a class="hp-fab hp-fab-wa" href="' + WHATSAPP + '" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp">' + ICON_WA + '<span>Écrivez-nous sur WhatsApp</span></a>';
      document.body.appendChild(box);
    }
  }

  function hydrated() {
    for (var k in document) if (k.indexOf("__reactContainer$") === 0) return true;
    return false;
  }

  function start() {
    install();
    // React peut repeindre le <body> : on réinstalle si nos éléments disparaissent
    new MutationObserver(function () {
      if ((!document.querySelector(".hp-fabs") && !document.querySelector(".page-nuit")) || !document.getElementById("hp-extras-style")) install();
    }).observe(document.documentElement, { childList: true, subtree: true });
  }

  // Pilule de navigation au défilement, pour les pages sans React (page Réserver, aperçu local).
  // Sur l'accueil en ligne, c'est le composant Navbar de Next.js qui s'en charge.
  var GLASS = ["glass", "shadow-[0_8px_40px_-12px_rgba(23,37,38,0.18)]", "ring-1", "ring-ink/5"];
  function navScroll() {
    var on = window.scrollY > 24;
    var dark = document.querySelector("header nav.nuit-nav");
    if (dark) dark.classList.toggle("is-scrolled", on);
    var light = document.querySelector("header nav.rounded-full:not(.nuit-nav)");
    if (light) {
      GLASS.forEach(function (c) { light.classList.toggle(c, on); });
      light.classList.toggle("bg-transparent", !on);
    }
  }

  var isNext = !!document.querySelector('script[src*="/_next/"]');
  if (!isNext) {
    var go = function () {
      start();
      navScroll();
      window.addEventListener("scroll", navScroll, { passive: true });
    };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go);
    else go();
  } else {
    var tries = 0;
    (function wait() {
      if (hydrated() || ++tries > 100) start();
      else setTimeout(wait, 50);
    })();
  }
})();
