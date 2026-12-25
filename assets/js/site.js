// Kyne Robotics site behaviour: mobile menu, reveal on scroll, stickers you can move,
// videos that play only while visible, hero pause control, the contact form, and the
// application and updates forms. Sets no cookies and stores nothing in the browser.
(function () {
  "use strict";

  var doc = document.documentElement;
  doc.classList.add("js");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Mobile menu
  var menu = document.getElementById("mobile-menu");
  var openBtn = document.querySelector("[data-menu-open]");
  var closeBtn = document.querySelector("[data-menu-close]");
  function setMenu(open) {
    if (!menu) return;
    menu.classList.toggle("is-open", open);
    menu.setAttribute("aria-hidden", open ? "false" : "true");
    if (openBtn) openBtn.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.style.overflow = open ? "hidden" : "";
    if (open && closeBtn) closeBtn.focus();
    if (!open && openBtn) openBtn.focus();
  }
  if (openBtn) openBtn.addEventListener("click", function () { setMenu(true); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setMenu(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menu && menu.classList.contains("is-open")) setMenu(false);
  });
  if (menu) {
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setMenu(false); });
    });
  }

  // Reveal on scroll
  var revealEls = document.querySelectorAll("[data-reveal]");
  if (!("IntersectionObserver" in window) || reduceMotion) {
    revealEls.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var revealer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          revealer.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    revealEls.forEach(function (el) { revealer.observe(el); });
  }

  // Hero stickers can be picked up and moved with a mouse
  if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll(".hero__stickers .sticker").forEach(function (el) {
      var x = 0, y = 0, from = null;
      el.addEventListener("pointerdown", function (e) {
        if (e.button !== 0) return;
        e.preventDefault();
        from = { x: e.clientX - x, y: e.clientY - y };
        el.setPointerCapture(e.pointerId);
        el.classList.add("is-held");
      });
      el.addEventListener("pointermove", function (e) {
        if (!from) return;
        x = e.clientX - from.x;
        y = e.clientY - from.y;
        el.style.translate = x + "px " + y + "px";
      });
      ["pointerup", "pointercancel"].forEach(function (type) {
        el.addEventListener(type, function () { from = null; el.classList.remove("is-held"); });
      });
    });
  }

  // Videos marked data-autoplay play muted while on screen and pause off screen.
  // With reduced motion they stay on their poster until the visitor presses play.
  var autoVideos = document.querySelectorAll("video[data-autoplay]");
  function tryPlay(v) {
    if (v.dataset.userPaused === "1") return;
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  }
  autoVideos.forEach(function (v) {
    v.muted = true;
    // The pause event fires after pause() returns, so the observer's flag is cleared here.
    v.addEventListener("pause", function () {
      if (v.dataset.observerPause === "1") v.dataset.observerPause = "0";
      else v.dataset.userPaused = "1";
    });
    v.addEventListener("play", function () { v.dataset.userPaused = "0"; });
  });
  if (!reduceMotion && "IntersectionObserver" in window) {
    var player = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var v = entry.target;
        if (entry.isIntersecting) {
          if (v.preload === "none") v.preload = "auto";
          tryPlay(v);
        } else if (!v.paused) {
          v.dataset.observerPause = "1";
          v.pause();
        }
      });
    }, { threshold: 0.25 });
    autoVideos.forEach(function (v) { player.observe(v); });
  }

  // Hero pause and play control
  var heroVideo = document.querySelector(".hero__media video");
  var heroToggle = document.querySelector(".hero__toggle");
  if (heroVideo && heroToggle) {
    var label = heroToggle.querySelector("[data-label]");
    function syncToggle() {
      var playing = !heroVideo.paused;
      heroToggle.setAttribute("aria-pressed", playing ? "false" : "true");
      if (label) label.textContent = playing ? "Pause video" : "Play video";
    }
    heroToggle.addEventListener("click", function () {
      if (heroVideo.paused) { heroVideo.dataset.userPaused = "0"; tryPlay(heroVideo); }
      else { heroVideo.pause(); }
    });
    heroVideo.addEventListener("play", syncToggle);
    heroVideo.addEventListener("pause", syncToggle);
    syncToggle();
  }

  // Contact form: compose an email to the address in data-email.
  var form = document.querySelector("form[data-email]");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var data = new FormData(form);
      var lines = [];
      var labels = { name: "Name", email: "Email", organisation: "Organisation", topic: "About", message: "Message" };
      Object.keys(labels).forEach(function (key) {
        var value = (data.get(key) || "").toString().trim();
        if (value) lines.push(labels[key] + ": " + value);
      });
      var subject = (data.get("topic") || "Message") + " from " + (data.get("name") || "the website");
      var href = "mailto:" + form.dataset.email +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(lines.join("\n\n"));
      window.location.href = href;
      var status = form.querySelector(".form__status");
      if (status) {
        status.textContent = "Your email app should open with the message filled in. If it does not, write to " +
          form.dataset.email + " and we will pick it up from there.";
        status.classList.add("is-visible");
      }
    });
  }

  // Questions that only apply to some people: data-show-if="field=value" on a block shows it
  // when that choice is ticked. Hidden blocks are disabled, so they are neither required nor sent.
  document.querySelectorAll("form").forEach(function (f) {
    var blocks = Array.prototype.slice.call(f.querySelectorAll("[data-show-if]"));
    if (!blocks.length) return;
    function update() {
      blocks.forEach(function (block) {
        var rule = block.dataset.showIf.split("=");
        var on = Array.prototype.some.call(f.querySelectorAll('[name="' + rule[0] + '"]:checked'), function (i) { return i.value === rule[1]; });
        block.hidden = !on;
        block.querySelectorAll("input, select, textarea").forEach(function (i) { i.disabled = !on; });
      });
    }
    // Choosing a role ticks the matching "at the moment" answer, until the visitor changes that themselves
    var now = f.querySelectorAll('[name="now"]');
    var touched = false;
    var implied = { Student: "Studying", Founder: "Working", Engineer: "Working" };
    f.addEventListener("change", function (e) {
      if (e.target.name === "now") touched = true;
      if (e.target.name === "role" && !touched) {
        now.forEach(function (i) { i.checked = i.value === implied[e.target.value]; });
      }
      update();
    });
    f.addEventListener("reset", function () { touched = false; setTimeout(update); });
    update();
  });

  // Groups of tick boxes where at least one is needed
  function checkGroups(f) {
    f.querySelectorAll("[data-need-one]").forEach(function (group) {
      var first = group.querySelector("input");
      first.setCustomValidity(group.querySelector("input:checked") ? "" : group.dataset.needOne);
    });
  }

  // The application and updates forms post to the Kit form named in data-kit-form. Every field is sent
  // under its own name, which is the key of a Kit custom field. Kit answers in JSON: "success",
  // "quarantined" (its bot check, which we open for the visitor) or "failed".
  document.querySelectorAll("form[data-kit-form]").forEach(function (kf) {
    var status = kf.querySelector(".form__status");
    var button = kf.querySelector("button[type=submit]");
    var isApplication = "application" in kf.dataset;
    var notSent = ["email", "city_other", "now"];
    function say(text, isError) {
      if (!status) return;
      status.textContent = text;
      status.classList.toggle("is-error", !!isError);
      status.classList.add("is-visible");
    }
    kf.noValidate = true;
    kf.addEventListener("change", function () { checkGroups(kf); });
    kf.addEventListener("submit", function (e) {
      e.preventDefault();
      checkGroups(kf);
      if (!kf.reportValidity()) return;
      var data = new FormData(kf);
      var today = new Date().toISOString().slice(0, 10);
      var fields = {};
      data.forEach(function (value, key) {
        value = value.toString().trim();
        if (!value || notSent.indexOf(key) !== -1) return;
        fields[key] = fields[key] ? fields[key] + ", " + value : value;
      });
      var elsewhere = (data.get("city_other") || "").toString().trim();
      if (elsewhere) fields.city += ": " + elsewhere;
      // The date shows when someone agreed to updates. Left out when they didn't, so blank means no.
      if (fields.email_updates) fields.email_updates += ", " + today;
      if (isApplication) fields.applied_on = today;
      var body = new FormData();
      body.append("email_address", (data.get("email") || "").toString().trim());
      Object.keys(fields).forEach(function (key) { body.append("fields[" + key + "]", fields[key]); });
      if (button) button.disabled = true;
      say(isApplication ? "Sending your application…" : "Adding you to the list…");
      fetch("https://app.kit.com/forms/" + kf.dataset.kitForm + "/subscriptions", {
        method: "POST", body: body, headers: { Accept: "application/json" }, credentials: "omit"
      })
        .then(function (res) { return res.json(); })
        .then(function (json) {
          if (json.status === "success") {
            kf.reset();
            say(kf.dataset.done);
          } else if (json.status === "quarantined" && json.url) {
            say("One more step: Kit, our email provider, needs a quick check that you're not a bot. Opening it now.");
            window.location.href = json.url;
          } else {
            throw new Error("failed");
          }
        })
        .catch(function () {
          say("That didn't go through. Your answers are still here, so try again in a minute, or email hello@kynerobotics.com.", true);
        })
        .then(function () { if (button) button.disabled = false; });
    });
  });
})();
