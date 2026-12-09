(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (t) { return String(t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };

  /* ---------- mobile menu */
  var menu = $(".menu"), links = $("#nav-links");
  if (menu && links) {
    var setMenu = function (open) {
      menu.setAttribute("aria-expanded", open);
      menu.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      links.classList.toggle("open", open);
    };
    menu.addEventListener("click", function () { setMenu(menu.getAttribute("aria-expanded") !== "true"); });
    links.addEventListener("click", function (e) { if (e.target.tagName === "A") setMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
  }

  /* ---------- work carousel */
  var track = $(".track");
  if (track) {
    var slides = $$(".slide", track), tabs = $$(".car-tabs button"), count = $(".car-count b");
    var prev = $('.car-btn[data-dir="-1"]'), next = $('.car-btn[data-dir="1"]');
    var current = 0;
    var go = function (i) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      track.scrollTo({ left: slides[i].offsetLeft - track.offsetLeft, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    };
    var sync = function () {
      var w = track.clientWidth, i = Math.round(track.scrollLeft / (slides[0].offsetWidth + 28));
      if (i === current && count.textContent) { /* still update buttons */ }
      current = Math.max(0, Math.min(slides.length - 1, i));
      count.textContent = current + 1;
      tabs.forEach(function (t, k) { t.setAttribute("aria-selected", k === current); });
      prev.disabled = current === 0; next.disabled = current === slides.length - 1;
      return w;
    };
    var raf;
    track.addEventListener("scroll", function () { cancelAnimationFrame(raf); raf = requestAnimationFrame(sync); }, { passive: true });
    prev.addEventListener("click", function () { go(current - 1); });
    next.addEventListener("click", function () { go(current + 1); });
    tabs.forEach(function (t, k) { t.addEventListener("click", function () { go(k); }); });
    track.addEventListener("keydown", function (e) {
      if (e.target !== track) return;
      if (e.key === "ArrowRight") { e.preventDefault(); go(current + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(current - 1); }
    });
    // drag with a mouse; touch uses native scrolling
    var down = false, startX = 0, startLeft = 0, moved = false;
    track.addEventListener("pointerdown", function (e) {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      down = true; moved = false; startX = e.clientX; startLeft = track.scrollLeft;
    });
    window.addEventListener("pointermove", function (e) {
      if (!down) return;
      var dx = e.clientX - startX;
      if (!moved && Math.abs(dx) > 6) { moved = true; track.classList.add("dragging"); }
      if (moved) track.scrollLeft = startLeft - dx;
    });
    window.addEventListener("pointerup", function (e) {
      if (!down) return;
      down = false;
      if (moved) {
        track.classList.remove("dragging");
        var dx = e.clientX - startX, step = Math.abs(dx) > 80 ? (dx < 0 ? 1 : -1) : 0;
        go(Math.round(startLeft / (slides[0].offsetWidth + 28)) + step);
      }
    });
    // deep link: #w-slug opens that slide
    var hash = location.hash.replace("#", "");
    if (hash.indexOf("w-") === 0) {
      var target = document.getElementById(hash);
      var k = slides.indexOf(target);
      if (k > -1) { setTimeout(function () { $("#work").scrollIntoView(); track.scrollLeft = slides[k].offsetLeft - track.offsetLeft; }, 50); }
    }
    sync();
  }

  /* ---------- skills: show where each tool was used */
  var proof = window.__PROOF, slugs = window.__SLUGS || {};
  var chips = $$(".chips button");
  if (chips.length && proof) {
    var k = $(".proof-k"), v = $(".proof-v"), pl = $(".proof-links");
    chips.forEach(function (c) { if (proof[c.dataset.skill]) c.classList.add("used"); });
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        var on = c.getAttribute("aria-pressed") !== "true";
        chips.forEach(function (o) { o.setAttribute("aria-pressed", "false"); });
        if (!on) { k.textContent = "Nothing selected"; v.textContent = "Pick a tool to see the projects that use it."; pl.innerHTML = ""; return; }
        c.setAttribute("aria-pressed", "true");
        var s = c.dataset.skill, used = proof[s] || [];
        k.textContent = s;
        if (used.length) {
          v.textContent = "Used in " + used.length + (used.length === 1 ? " project:" : " projects:");
          pl.innerHTML = used.map(function (n) { return '<a href="projects/' + esc(slugs[n]) + '/">' + esc(n) + "</a>"; }).join("");
        } else {
          v.textContent = "Part of my wider toolkit, from coursework and certifications rather than one featured project.";
          pl.innerHTML = "";
        }
      });
    });
  }

  /* ---------- copy email */
  $$(".copy").forEach(function (b) {
    b.addEventListener("click", function () {
      var done = function () { b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy email"; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(b.dataset.copy).then(done, function () { b.textContent = "Press Ctrl+C"; });
    });
  });

  /* ---------- terminal */
  var term = $(".term");
  if (term) {
    var data = JSON.parse(term.dataset.term), out = $(".term-out", term), input = $("input", term);
    var print = function (h) { var d = document.createElement("div"); d.innerHTML = h; out.appendChild(d); out.scrollTop = out.scrollHeight; };
    var cmds = {
      help: function () {
        return ['<span class="c-b">Commands</span>',
          "  whoami            who's at the keyboard",
          "  projects          everything I've built",
          "  open &lt;name&gt;       open a case study",
          "  cat findings.log  bugs I found in my own code",
          "  skills            the stack",
          "  resume            the résumé page",
          "  contact           how to reach me",
          "  ls, clear",
          '<span class="c-m">  try </span><span class="c-r">sudo hire-me</span>'].join("\n");
      },
      whoami: function () { return "Shivam Shinde. Full-stack developer and EC-Council Certified Ethical Hacker.\nFinal year, B.Tech CSE at VIT Bhopal. CGPA 8.47.\nI build software, then I try to break it."; },
      projects: function () { return data.projects.map(function (p) { return '<span class="c-b">' + esc(p[0]).padEnd(13) + "</span>" + esc(p[1]); }).join("\n") + '\n<span class="c-m">open a case study with: open threatweave</span>'; },
      skills: function () { return data.skills.map(function (g) { return '<span class="c-b">' + esc(g[0]) + "</span>\n  " + g[1].map(esc).join(", "); }).join("\n"); },
      ls: function () { return "projects/  findings.log  resume.pdf  contact.txt"; },
      contact: function () { return 'email     <a href="mailto:' + esc(data.email) + '">' + esc(data.email) + '</a>\nlinkedin  <a href="https://www.linkedin.com/in/shivam-shinde01" target="_blank" rel="noopener">shivam-shinde01</a>\ngithub    <a href="https://github.com/Shivam0832" target="_blank" rel="noopener">Shivam0832</a>'; },
      resume: function () { setTimeout(function () { location.href = "resume/"; }, 500); return '<span class="c-g">Opening the résumé…</span>'; }
    };
    var findings = function () { return data.findings.map(function (f) { return '<span class="c-m">' + f[0] + '</span>  <span class="' + (f[1] === "High" ? "c-r" : "c-b") + '">' + esc(f[1]).padEnd(9) + "</span> " + esc(f[2]) + ' <span class="c-m">(' + esc(f[3]) + ")</span>"; }).join("\n") + '\n<span class="c-g">All patched. Each has a regression test.</span>'; };
    var run = function (raw) {
      var line = raw.trim(); if (!line) return;
      print('<span class="c-g">guest@shivam:~$</span> ' + esc(line));
      var parts = line.toLowerCase().split(/\s+/), c = parts[0], a = parts.slice(1).join(" ");
      if (c === "clear") { out.innerHTML = ""; return; }
      if (c === "cat") { print(a === "findings.log" ? findings() : a === "contact.txt" ? cmds.contact() : '<span class="c-r">cat: ' + esc(a || "?") + ": no such file</span>"); return; }
      if (c === "sudo") {
        if (a === "hire-me") { print('<span class="c-g">[sudo] access granted.</span>\nDrafting an email to Shivam…'); setTimeout(function () { location.href = "mailto:" + data.email + "?subject=" + encodeURIComponent("Let's talk about a role"); }, 700); }
        else print('<span class="c-r">guest is not in the sudoers file.</span> <span class="c-m">This incident will be reported.</span>');
        return;
      }
      if (c === "open") {
        var hit = data.projects.filter(function (p) { return p[0].toLowerCase().replace(/\s+/g, "") === a.replace(/\s+/g, "") || p[2] === a; })[0];
        if (hit) { print('<span class="c-g">Opening ' + esc(hit[0]) + "…</span>"); setTimeout(function () { location.href = "projects/" + hit[2] + "/"; }, 500); }
        else print('<span class="c-r">open: no project called "' + esc(a) + '".</span> Try <span class="c-b">projects</span>.');
        return;
      }
      if (cmds[c]) print(cmds[c]()); else print('<span class="c-r">' + esc(c) + ": command not found.</span> Type <span class=\"c-b\">help</span>.");
    };
    print('<span class="c-m">Welcome. Type</span> <span class="c-b">help</span> <span class="c-m">to see what this shell can do.</span>');
    var history = [], hi = 0;
    $(".term-in", term).addEventListener("submit", function (e) { e.preventDefault(); if (input.value.trim()) { history.push(input.value); hi = history.length; } run(input.value); input.value = ""; });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowUp" && history.length) { e.preventDefault(); hi = Math.max(0, hi - 1); input.value = history[hi]; }
      else if (e.key === "ArrowDown" && history.length) { e.preventDefault(); hi = Math.min(history.length, hi + 1); input.value = history[hi] || ""; }
      else if (e.key === "Tab") {
        var all = Object.keys(cmds).concat(["clear", "cat findings.log", "sudo hire-me", "open "]);
        var m = all.filter(function (x) { return x.indexOf(input.value.toLowerCase()) === 0; });
        if (input.value && m.length === 1) { e.preventDefault(); input.value = m[0]; }
      }
    });
    $$(".term-chips button", term).forEach(function (b) { b.addEventListener("click", function () { run(b.dataset.cmd); input.focus({ preventScroll: true }); }); });
  }

  /* ---------- résumé editions */
  var sw = $$(".r-switch button");
  if (sw.length) {
    var pdfs = window.__PDFS || {}, dl = $(".r-dl");
    var pick = function (ed, push) {
      if (!pdfs[ed]) ed = "software";
      sw.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.edition === ed); });
      $$(".sheet").forEach(function (s) { s.hidden = s.dataset.edition !== ed; });
      dl.href = pdfs[ed];
      if (push) history.replaceState(null, "", ed === "software" ? location.pathname : "?edition=" + ed);
    };
    sw.forEach(function (b) { b.addEventListener("click", function () { pick(b.dataset.edition, true); }); });
    pick(new URLSearchParams(location.search).get("edition") || "software", false);
    $(".r-print").addEventListener("click", function () { window.print(); });
  }
})();
