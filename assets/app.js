(function () {
  "use strict";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Sticky header shadow + back to top */
  var header = document.getElementById("siteHeader");
  var backTop = document.getElementById("backTop");
  function onScroll() {
    if (header) header.classList.toggle("scrolled", window.scrollY > 8);
    if (backTop) backTop.classList.toggle("show", window.scrollY > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (backTop) backTop.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: reduced ? "auto" : "smooth" });
  });

  /* Desktop dropdowns: click toggles, Esc closes, outside click closes */
  var drops = Array.prototype.slice.call(document.querySelectorAll(".has-drop"));
  function closeDrops(except) {
    drops.forEach(function (d) {
      if (d !== except) {
        d.classList.remove("open");
        var b = d.querySelector(".nav-link");
        if (b) b.setAttribute("aria-expanded", "false");
      }
    });
  }
  drops.forEach(function (d) {
    var btn = d.querySelector("button.nav-link");
    if (!btn) return;
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var willOpen = !d.classList.contains("open");
      closeDrops(d);
      d.classList.toggle("open", willOpen);
      btn.setAttribute("aria-expanded", willOpen ? "true" : "false");
    });
  });
  document.addEventListener("click", function () { closeDrops(null); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { closeDrops(null); closeMobile(); }
  });

  /* Mobile slide-out nav + accordions */
  var burger = document.getElementById("burger");
  var mobileNav = document.getElementById("mobileNav");
  var mobileClose = document.getElementById("mobileClose");
  var scrim = document.getElementById("scrim");
  function openMobile() {
    mobileNav.classList.add("open");
    mobileNav.setAttribute("aria-hidden", "false");
    burger.setAttribute("aria-expanded", "true");
    scrim.hidden = false;
    document.body.style.overflow = "hidden";
    if (mobileClose) mobileClose.focus();
  }
  function closeMobile() {
    if (!mobileNav || !mobileNav.classList.contains("open")) return;
    mobileNav.classList.remove("open");
    mobileNav.setAttribute("aria-hidden", "true");
    burger.setAttribute("aria-expanded", "false");
    scrim.hidden = true;
    document.body.style.overflow = "";
  }
  if (burger) burger.addEventListener("click", openMobile);
  if (mobileClose) mobileClose.addEventListener("click", closeMobile);
  if (scrim) scrim.addEventListener("click", closeMobile);
  document.querySelectorAll(".m-toggle").forEach(function (t) {
    t.addEventListener("click", function () {
      var group = t.parentElement;
      var open = group.classList.toggle("open");
      t.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  /* FAQ accordions */
  document.querySelectorAll(".faq-item").forEach(function (item) {
    var q = item.querySelector(".faq-q");
    var a = item.querySelector(".faq-a");
    if (!q || !a) return;
    q.addEventListener("click", function () {
      var open = item.classList.toggle("open");
      q.setAttribute("aria-expanded", open ? "true" : "false");
      a.hidden = !open;
    });
  });

  /* Scroll reveal */
  var revealEls = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* Gallery filters + lightbox */
  var filterBtns = document.querySelectorAll(".filter-btn");
  var galleryItems = document.querySelectorAll(".gallery-item");
  filterBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      filterBtns.forEach(function (b) { b.classList.remove("active"); b.setAttribute("aria-pressed", "false"); });
      btn.classList.add("active");
      btn.setAttribute("aria-pressed", "true");
      var f = btn.getAttribute("data-filter");
      galleryItems.forEach(function (item) {
        var show = f === "all" || item.getAttribute("data-cat") === f;
        item.classList.toggle("hide", !show);
        if (show) item.classList.add("in");
      });
    });
  });
  var lightbox = document.getElementById("lightbox");
  if (lightbox && typeof lightbox.showModal === "function") {
    var lbImg = document.getElementById("lightboxImg");
    var lbCap = document.getElementById("lightboxCaption");
    document.querySelectorAll(".gallery-open").forEach(function (btn) {
      btn.addEventListener("click", function () {
        lbImg.src = btn.getAttribute("data-full");
        lbImg.alt = btn.getAttribute("data-caption") || "";
        lbCap.textContent = btn.getAttribute("data-caption") || "";
        lightbox.showModal();
      });
    });
    document.getElementById("lightboxClose").addEventListener("click", function () { lightbox.close(); });
    lightbox.addEventListener("click", function (e) { if (e.target === lightbox) lightbox.close(); });
  }

  /* Newsletter: validate, honest about backend */
  var nlForm = document.getElementById("newsletterForm");
  if (nlForm) {
    nlForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var email = document.getElementById("newsletterEmail");
      var err = document.getElementById("newsletterError");
      var ok = document.getElementById("newsletterSuccess");
      var valid = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim());
      if (!valid) {
        err.textContent = "Please enter a valid email address.";
        err.hidden = false; ok.hidden = true; email.focus(); return;
      }
      err.hidden = true;
      ok.textContent = "Thank you. Your address passed validation, but the newsletter sending backend is not connected yet, so it has not been stored or subscribed. This notice will change once subscriptions are live.";
      ok.hidden = false;
    });
  }

  /* Quote form: validation + prepared summary, nothing sent */
  var quoteForm = document.getElementById("quoteForm");
  if (quoteForm) {
    quoteForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var fields = [
        { id: "qName", test: function (v) { return v.trim().length >= 2; }, msg: "Please enter your name." },
        { id: "qContact", test: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || /^[+()\-.\s\d]{7,}$/.test(v.trim()); }, msg: "Please enter a valid email address or phone number." },
        { id: "qService", test: function (v) { return v !== ""; }, msg: "Please select a service." },
        { id: "qProperty", test: function (v) { return v !== ""; }, msg: "Please select a property type." },
        { id: "qDesc", test: function (v) { return v.trim().length >= 20; }, msg: "Please describe the problem or project in at least 20 characters." }
      ];
      var firstBad = null;
      fields.forEach(function (f) {
        var input = document.getElementById(f.id);
        var err = quoteForm.querySelector('[data-error-for="' + f.id + '"]');
        var valid = f.test(input.value);
        if (err) { err.textContent = valid ? "" : f.msg; err.hidden = valid; }
        input.setAttribute("aria-invalid", valid ? "false" : "true");
        if (!valid && !firstBad) firstBad = input;
      });
      var summary = document.getElementById("quoteSummary");
      if (firstBad) { summary.hidden = true; firstBad.focus(); return; }
      function val(id) { return document.getElementById(id).value.trim(); }
      function esc(s) { return s.replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
      summary.innerHTML = "<h3>Your enquiry is prepared</h3>" +
        "<p><strong>Online sending is not connected yet, so this enquiry has not been sent or stored.</strong> " +
        "Copy the summary below and share it with a qualified local plumber, or keep it ready for when verified contact details are published here.</p>" +
        "<dl><dt>Name</dt><dd>" + esc(val("qName")) + "</dd>" +
        "<dt>Contact</dt><dd>" + esc(val("qContact")) + "</dd>" +
        "<dt>Service</dt><dd>" + esc(val("qService")) + "</dd>" +
        "<dt>Property type</dt><dd>" + esc(val("qProperty")) + "</dd>" +
        "<dt>Preferred timing</dt><dd>" + esc(val("qTiming")) + "</dd>" +
        "<dt>Description</dt><dd>" + esc(val("qDesc")) + "</dd></dl>";
      summary.hidden = false;
      summary.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "center" });
    });
  }

  /* Search */
  var searchForm = document.getElementById("searchForm");
  if (searchForm) {
    var input = document.getElementById("searchInput");
    var results = document.getElementById("searchResults");
    var status = document.getElementById("searchStatus");
    var suggest = document.getElementById("searchSuggest");
    var index = [];
    var popular = ["Burst pipe", "Tankless water heater", "Drain cleaning", "Leak detection", "Sewer line", "Low water pressure", "Cost guides", "Emergency plumbing"];
    popular.forEach(function (term) {
      var chip = document.createElement("button");
      chip.type = "button"; chip.className = "suggest-chip"; chip.textContent = term;
      chip.addEventListener("click", function () { input.value = term; runSearch(term); });
      suggest.appendChild(chip);
    });
    function esc(s) { return s.replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
    function runSearch(q) {
      q = (q || "").trim().toLowerCase();
      if (!q) { results.innerHTML = ""; status.textContent = "Type a term or choose a suggestion to search services, guides, articles and FAQs."; return; }
      var terms = q.split(/\s+/);
      var scored = index.map(function (item) {
        var hay = (item.title + " " + item.category + " " + item.description + " " + item.keywords).toLowerCase();
        var score = 0;
        terms.forEach(function (t) {
          if (item.title.toLowerCase().indexOf(t) !== -1) score += 5;
          if (hay.indexOf(t) !== -1) score += 2;
        });
        if (hay.indexOf(q) !== -1) score += 6;
        return { item: item, score: score };
      }).filter(function (r) { return r.score > 0; })
        .sort(function (a, b) { return b.score - a.score; }).slice(0, 24);
      if (!scored.length) {
        status.textContent = "No results for \"" + q + "\". Try a broader term such as pipe, heater, drain or leak.";
        results.innerHTML = '<div class="search-hit"><h3>No results found</h3><p>Browse <a href="/services/">plumbing services</a>, <a href="/guides/">guides</a> or <a href="/faqs/">FAQs</a> instead.</p></div>';
        return;
      }
      status.textContent = scored.length + (scored.length === 1 ? " result" : " results") + " for \"" + q + "\"";
      results.innerHTML = scored.map(function (r) {
        return '<article class="search-hit"><span class="card-cat">' + esc(r.item.category) + '</span>' +
          '<h3><a href="' + esc(r.item.url) + '">' + esc(r.item.title) + "</a></h3><p>" + esc(r.item.description) + "</p></article>";
      }).join("");
    }
    fetch("/assets/search-index.json").then(function (r) { return r.json(); }).then(function (data) {
      index = data;
      var params = new URLSearchParams(window.location.search);
      var q = params.get("q") || "";
      if (q) { input.value = q; runSearch(q); }
      else status.textContent = "Search " + index.length + " services, guides, articles and FAQs.";
    }).catch(function () {
      status.textContent = "Search index could not be loaded. Browse services and guides from the main menu.";
    });
    searchForm.addEventListener("submit", function (e) { e.preventDefault(); runSearch(input.value); });
    input.addEventListener("input", function () { runSearch(input.value); });
    document.getElementById("searchClear").addEventListener("click", function () {
      input.value = ""; runSearch(""); input.focus();
    });
  }
})();
