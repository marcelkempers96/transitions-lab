/* Transitions Lab · Fillable Template layer.
 *
 * Activates on any page carrying  data-template="fillable"  on <html>, <body>
 * or a main wrapper. Does four things:
 *   1. Converts empty <td>s in .tbl tables into text inputs or textareas
 *      (textarea for the Measurement-partner / open-ended columns) and
 *      persists every value to localStorage, keyed by field path.
 *   2. Converts .checklist <li> rows into real <input type="checkbox">
 *      controls, also persisted.
 *   3. Wraps each <h2> section in a [data-step] block and, on phone-width
 *      viewports (<= 720px), replaces scroll with a Next / Prev stepper
 *      (desktop keeps continuous scroll). A small "Steps / Scroll"
 *      toggle is added above the first section for phones that prefer
 *      the long page.
 *   4. Appends a Generate-PDF CTA at the end that asks for an email
 *      (unless already given for a report), POSTs it to /api/subscribe
 *      (source = the page's data-template-source value), loads jsPDF +
 *      autoTable on demand, and builds a properly-typeset PDF from the
 *      live field values.
 *
 * Key semantics:
 *   - Progressive enhancement: the original static page remains valid,
 *     JS only upgrades it.
 *   - Idempotent: running twice is a no-op.
 *   - No network calls at load. Libraries load only when the user clicks
 *     "Generate PDF".
 */
(function () {
  "use strict";

  var ROOT = document.querySelector('[data-template="fillable"]') || document.body;
  if (!ROOT || ROOT.dataset.templateEnhanced === "1") return;
  ROOT.dataset.templateEnhanced = "1";

  // Prefer a dedicated main element if present, otherwise fall back to body.
  var MAIN =
    document.querySelector('main[data-template="fillable"]') ||
    document.querySelector('[data-template-main]') ||
    document.querySelector('main') ||
    document.body;

  var SLUG = (ROOT.dataset.templateSource || "template").toLowerCase();
  var LS_PREFIX = "tl_tpl_" + SLUG + "_";
  var LS_UNLOCKED = "tl_report_unlocked_v1"; // shared with /report-* pages
  var LS_EMAIL    = "tl_report_email_v1";

  // ---------------------------------------------------------------- storage
  function lsGet(k, fallback) {
    try { var v = localStorage.getItem(LS_PREFIX + k); return v == null ? fallback : v; }
    catch (_) { return fallback; }
  }
  function lsSet(k, v) { try { localStorage.setItem(LS_PREFIX + k, v); } catch (_) {} }

  // --------------------------------------------- 1. make tables fillable
  var OPEN_ENDED_RE = /(what the data|what it suggests|action taken|what is being|what we cannot|verdict|entry|value|baseline|midline|endline|open\)|note|comment)/i;

  function cellIsOpenEnded(headerText, rowFirstCell) {
    var s = (headerText || "") + " " + (rowFirstCell || "");
    return /open|what|verdict|note/i.test(s);
  }

  function enhanceTables() {
    var tables = MAIN.querySelectorAll('.tbl');
    tables.forEach(function (tbl, tIdx) {
      var headers = [].slice.call(tbl.querySelectorAll('thead th'));
      var headerLabels = headers.map(function (th) { return (th.textContent || "").trim(); });

      [].slice.call(tbl.querySelectorAll('tbody tr')).forEach(function (tr, rIdx) {
        var firstCellText = (tr.children[0] && tr.children[0].textContent) || "";
        [].slice.call(tr.children).forEach(function (td, cIdx) {
          var label = headerLabels[cIdx] || ("Column " + (cIdx + 1));
          td.setAttribute("data-label", label);
          // Skip cells that already have content (like row IDs "C1", "I1")
          // and cells that are marked as read-only via class.
          var existing = td.textContent.trim();
          if (existing.length > 0 && cIdx === 0) return; // row id column
          if (td.classList.contains('readonly') || existing.length > 0 && !/^\s*$/.test(existing)) return;

          // Replace the td's content with an input/textarea.
          var key = "t" + tIdx + "_r" + rIdx + "_c" + cIdx;
          var openEnded = cellIsOpenEnded(label, firstCellText);
          var saved = lsGet(key, "");
          var inp;
          if (openEnded) {
            inp = document.createElement("textarea");
            inp.rows = 2;
          } else {
            inp = document.createElement("input");
            inp.type = "text";
          }
          inp.className = "cell";
          inp.name = key;
          inp.setAttribute("autocomplete", "off");
          inp.setAttribute("spellcheck", "true");
          inp.value = saved;
          inp.addEventListener("input", function () { lsSet(key, inp.value); });
          td.textContent = "";
          td.appendChild(inp);
        });
      });
    });
  }

  // --------------------------------------- 2. make checklists interactive
  function enhanceChecklists() {
    [].slice.call(MAIN.querySelectorAll('.checklist')).forEach(function (ul, cIdx) {
      [].slice.call(ul.children).forEach(function (li, iIdx) {
        if (li.querySelector('input[type="checkbox"]')) return; // idempotent
        var key = "chk" + cIdx + "_" + iIdx;
        var saved = lsGet(key, "") === "1";
        var cb = document.createElement("input");
        cb.type = "checkbox";
        cb.name = key;
        cb.checked = saved;
        var lbl = document.createElement("span");
        lbl.className = "lbl";
        while (li.firstChild) lbl.appendChild(li.firstChild);
        li.appendChild(cb);
        li.appendChild(lbl);
        if (saved) li.classList.add("checked");
        li.addEventListener("click", function (e) {
          if (e.target.tagName === "A") return;
          if (e.target !== cb) cb.checked = !cb.checked;
          lsSet(key, cb.checked ? "1" : "0");
          li.classList.toggle("checked", cb.checked);
        });
      });
    });
  }

  // ----------------------------------------- 3. mobile step-by-step nav
  function groupIntoSteps() {
    // Walk the direct children of MAIN once and group each <h2> plus
    // the following siblings up to the next <h2> or <section> into a
    // step container. The inserted blocks preserve the original DOM
    // order and nothing else moves.
    // Pick the container whose children are the sections to wrap. If
    // MAIN is <body>, we wrap each top-level block instead.
    var host = MAIN;
    // Find the first h2 — that anchors the step grouping.
    var firstH2 = host.querySelector('h2');
    if (!firstH2) return [];
    var parent = firstH2.parentElement;
    if (!parent) return [];

    var children = [].slice.call(parent.children);
    // Skip anything before the first h2 (page lede etc.) — leave as-is.
    var startIdx = children.indexOf(firstH2);
    var steps = [];
    var buf = null;
    for (var i = startIdx; i < children.length; i++) {
      var node = children[i];
      // A sibling that opens a new "chapter": h2, or an explicit
      // section with data-step-boundary.
      var isBoundary = node.tagName === "H2" ||
                       (node.tagName === "SECTION" && node.hasAttribute("data-step-boundary")) ||
                       node.tagName === "FOOTER";
      if (node.tagName === "FOOTER") break; // never wrap the site footer
      if (node.classList && (node.classList.contains("tf-export") || node.classList.contains("tf-stepper") || node.classList.contains("tf-mode-toggle"))) continue;
      if (isBoundary) {
        if (buf) steps.push(buf);
        buf = document.createElement("div");
        buf.className = "tf-step";
        buf.setAttribute("data-step", String(steps.length));
        parent.insertBefore(buf, node);
      }
      if (buf) buf.appendChild(node);
    }
    if (buf) steps.push(buf);
    // Also wrap the trailing <hr>s into their owning step rather than
    // leaving one dangling at the end.
    return steps;
  }

  function wireStepper(steps) {
    if (!steps.length) return;
    // mode toggle
    var toggle = document.createElement("div");
    toggle.className = "tf-mode-toggle";
    toggle.innerHTML =
      '<span>View as</span>' +
      '<button type="button" data-mode="scroll" aria-pressed="true">Long page</button>' +
      '<button type="button" data-mode="steps"  aria-pressed="false">Step by step</button>';
    steps[0].parentNode.insertBefore(toggle, steps[0]);

    var stepper = document.createElement("div");
    stepper.className = "tf-stepper";
    stepper.innerHTML =
      '<div class="tf-stepper__row">' +
      '  <button type="button" class="tf-prev" aria-label="Previous section">\u2190 Prev</button>' +
      '  <div class="tf-stepper__status"></div>' +
      '  <button type="button" class="tf-next primary" aria-label="Next section">Next \u2192</button>' +
      '  <div class="tf-stepper__progress"><div class="tf-stepper__progress-fill"></div></div>' +
      '</div>';
    steps[steps.length - 1].parentNode.appendChild(stepper);

    var cur = parseInt(lsGet("step", "0"), 10) || 0;
    if (cur >= steps.length) cur = 0;

    function go(i) {
      cur = Math.max(0, Math.min(steps.length - 1, i));
      steps.forEach(function (s, idx) { s.classList.toggle("active", idx === cur); });
      stepper.querySelector(".tf-stepper__status").textContent =
        ("0" + (cur + 1)).slice(-2) + " \u2014 " + ("0" + steps.length).slice(-2);
      stepper.querySelector(".tf-prev").disabled = cur === 0;
      stepper.querySelector(".tf-next").textContent = cur === steps.length - 1 ? "Done" : "Next \u2192";
      stepper.querySelector(".tf-stepper__progress-fill").style.width =
        (((cur + 1) / steps.length) * 100) + "%";
      lsSet("step", String(cur));
      // Scroll the active step into view (smooth on touch devices).
      steps[cur].scrollIntoView({ block: "start", behavior: "smooth" });
    }

    stepper.querySelector(".tf-prev").addEventListener("click", function () { go(cur - 1); });
    stepper.querySelector(".tf-next").addEventListener("click", function () {
      if (cur === steps.length - 1) {
        // "Done" rolls down to the PDF export at the bottom.
        var exp = document.querySelector(".tf-export");
        if (exp) exp.scrollIntoView({ block: "start", behavior: "smooth" });
      } else {
        go(cur + 1);
      }
    });

    toggle.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        var mode = b.getAttribute("data-mode");
        setMode(mode);
      });
    });

    function setMode(mode) {
      ROOT.dataset.stepMode = mode === "steps" ? "on" : "off";
      toggle.querySelectorAll("button").forEach(function (bb) {
        bb.setAttribute("aria-pressed", String(bb.getAttribute("data-mode") === mode));
      });
      if (mode === "steps") go(cur); // apply active class
    }

    // Default to steps on narrow screens the first time.
    var defaultMode = window.matchMedia("(max-width: 720px)").matches ? "steps" : "scroll";
    setMode(lsGet("mode", defaultMode));
    go(cur);
  }

  // ----------------------------------------- 4. generate PDF export
  function buildFormData() {
    var data = { tables: [], checklists: [], meta: { source: SLUG, at: new Date().toISOString() } };
    var tables = MAIN.querySelectorAll('.tbl');
    tables.forEach(function (tbl, tIdx) {
      var headers = [].slice.call(tbl.querySelectorAll('thead th')).map(function (th) { return (th.textContent || "").trim(); });
      var caption = "";
      // Nearest preceding h2 or h3 is the table title.
      var prev = tbl.closest('.table-wrap') || tbl;
      while (prev && prev.previousElementSibling) {
        prev = prev.previousElementSibling;
        if (prev.tagName === "H2" || prev.tagName === "H3") { caption = prev.textContent.trim(); break; }
      }
      var rows = [].slice.call(tbl.querySelectorAll('tbody tr')).map(function (tr) {
        return [].slice.call(tr.children).map(function (td) {
          var inp = td.querySelector('.cell');
          return inp ? (inp.value || "") : (td.textContent || "").trim();
        });
      });
      data.tables.push({ idx: tIdx, caption: caption, headers: headers, rows: rows });
    });

    var lists = MAIN.querySelectorAll('.checklist');
    lists.forEach(function (ul, cIdx) {
      var items = [].slice.call(ul.children).map(function (li) {
        var cb = li.querySelector('input[type="checkbox"]');
        var lbl = li.querySelector('.lbl');
        return {
          checked: !!(cb && cb.checked),
          text: lbl ? (lbl.textContent || "").trim() : (li.textContent || "").trim(),
        };
      });
      data.checklists.push({ idx: cIdx, items: items });
    });
    return data;
  }

  function loadScript(src) {
    return new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = src; s.async = true;
      s.onload = function () { resolve(); };
      s.onerror = function () { reject(new Error("Failed to load " + src)); };
      document.head.appendChild(s);
    });
  }

  function emailOK(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); }

  function submitEmail(email) {
    try {
      fetch("/api/subscribe", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email, source: "template-" + SLUG }),
        keepalive: true,
      }).catch(function () {});
    } catch (_) {}
    try { localStorage.setItem(LS_UNLOCKED, "1"); localStorage.setItem(LS_EMAIL, email); } catch (_) {}
  }

  function getUnlockedEmail() {
    try { return localStorage.getItem(LS_UNLOCKED) ? (localStorage.getItem(LS_EMAIL) || "unlocked") : null; }
    catch (_) { return null; }
  }

  function appendExportBlock() {
    var meta = {
      title: document.title.replace(/\s*\|.*$/, "").trim(),
      source: SLUG,
    };
    var sec = document.createElement("section");
    sec.className = "tf-export";
    sec.id = "tfExport";
    sec.innerHTML =
      '<div class="wrap">' +
      '  <h3>Finish &amp; download your filled-in template.</h3>' +
      '  <p>Everything you have typed above stays on your device. When you are ready, leave an email and we will give you a formatted PDF that reflects what you filled in. One email keeps the Lab in touch with future updates.</p>' +
      '  <form class="tf-export__gate" id="tfGate">' +
      '    <input type="email" required placeholder="you@organisation.eu" autocomplete="email" aria-label="Your email">' +
      '    <button type="submit">Generate PDF &rarr;</button>' +
      '  </form>' +
      '  <div class="tf-export__ready" id="tfReady" hidden>' +
      '    <button type="button" id="tfRegen">Generate PDF again</button>' +
      '    <span class="tf-export__progress" id="tfProg"></span>' +
      '  </div>' +
      '  <p class="tf-export__err" id="tfErr"></p>' +
      '  <p class="tf-export__meta">' + meta.source.toUpperCase() + ' &middot; FILLED LOCALLY &middot; EMAIL STORED IN LAB LIST</p>' +
      '</div>';
    // Place it just before the site footer so the stepper doesn't need
    // to know about it.
    var footer = document.querySelector('footer.site') || document.body.lastElementChild;
    footer.parentNode.insertBefore(sec, footer);

    var gate = sec.querySelector('#tfGate');
    var ready = sec.querySelector('#tfReady');
    var err = sec.querySelector('#tfErr');

    function showReady() {
      gate.hidden = true;
      ready.hidden = false;
    }
    if (getUnlockedEmail()) showReady();

    gate.addEventListener('submit', function (e) {
      e.preventDefault();
      err.textContent = "";
      var email = (gate.querySelector('input[type=email]').value || "").trim();
      if (!emailOK(email)) { err.textContent = "Please check that email address."; return; }
      submitEmail(email);
      showReady();
      runGenerate();
    });
    sec.querySelector('#tfRegen').addEventListener('click', runGenerate);
  }

  // The PDF builder itself.
  async function runGenerate() {
    var err = document.getElementById('tfErr');
    var prog = document.getElementById('tfProg');
    err.textContent = "";
    prog.textContent = "Loading PDF engine\u2026";
    try {
      if (!window.jspdf || !window.jspdf.jsPDF) {
        await loadScript("https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js");
      }
      if (!(window.jspdf && window.jspdf.jsPDF) || !(window.jspdf.jsPDF.API && window.jspdf.jsPDF.API.autoTable)) {
        await loadScript("https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js");
      }
      prog.textContent = "Composing document\u2026";
      var data = buildFormData();
      var pdf = buildPdf(data);
      prog.textContent = "Saving\u2026";
      var slugDate = new Date().toISOString().slice(0, 10);
      pdf.save("transitions-lab-" + SLUG + "-" + slugDate + ".pdf");
      prog.textContent = "Saved. Generated " + slugDate + ".";
    } catch (ex) {
      console.error(ex);
      err.textContent = "Could not generate the PDF \u2014 " + (ex && ex.message ? ex.message : "unknown error") + ".";
      prog.textContent = "";
    }
  }

  function buildPdf(data) {
    var jsPDF = window.jspdf.jsPDF;
    var doc = new jsPDF({ unit: "pt", format: "a4" });
    var W = doc.internal.pageSize.getWidth();
    var pageH = doc.internal.pageSize.getHeight();
    var marginL = 48, marginR = 48, marginT = 60, marginB = 60;

    // Cover block ---------------------------------------------------------
    doc.setFillColor(17, 17, 16);
    doc.rect(0, 0, W, 170, "F");
    doc.setTextColor(250, 248, 242);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(10);
    doc.text("TRANSITIONS LAB \u00B7 FILLED TEMPLATE", marginL, marginT + 6);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(24);
    var title = document.title.replace(/\s*\|.*$/, "").trim() || "Template";
    doc.text(doc.splitTextToSize(title, W - marginL - marginR), marginL, marginT + 44);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(10);
    doc.setTextColor(201, 149, 49);
    doc.text(new Date().toISOString().slice(0, 10) + " \u00B7 " + data.meta.source.toUpperCase(),
             marginL, 150);

    doc.setTextColor(17, 17, 16);
    var y = 200;

    // Per section --------------------------------------------------------
    // Group tables by their caption (H2 title). We iterate over the data
    // order, keeping each table under the correct heading.
    var tables = data.tables;
    var seen = {};
    for (var i = 0; i < tables.length; i++) {
      var t = tables[i];
      // Heading if not already written.
      var cap = t.caption || "Section " + (i + 1);
      if (!seen[cap]) {
        seen[cap] = true;
        if (y > pageH - marginB - 80) { doc.addPage(); y = marginT; }
        doc.setFont("helvetica", "bold");
        doc.setFontSize(14);
        doc.setTextColor(17, 17, 16);
        var capLines = doc.splitTextToSize(cap, W - marginL - marginR);
        doc.text(capLines, marginL, y);
        y += capLines.length * 18 + 6;
      }
      // The table itself (via autoTable).
      doc.autoTable({
        startY: y,
        head: [t.headers],
        body: t.rows,
        margin: { left: marginL, right: marginR },
        styles: { font: "helvetica", fontSize: 9.5, cellPadding: 4, textColor: [60, 56, 50], lineColor: [216, 211, 195], lineWidth: 0.4 },
        headStyles: { fillColor: [242, 230, 168], textColor: [60, 56, 50], fontStyle: "bold", lineColor: [216, 211, 195], lineWidth: 0.4 },
        bodyStyles: { valign: "top" },
        alternateRowStyles: { fillColor: [250, 248, 242] },
        theme: "grid",
        pageBreak: "auto",
        rowPageBreak: "avoid",
      });
      y = doc.lastAutoTable.finalY + 18;
    }

    // Checklists ---------------------------------------------------------
    for (var c = 0; c < data.checklists.length; c++) {
      var list = data.checklists[c];
      if (y > pageH - marginB - 80) { doc.addPage(); y = marginT; }
      doc.setFont("helvetica", "bold");
      doc.setFontSize(12);
      doc.setTextColor(17, 17, 16);
      doc.text("Checklist " + (c + 1), marginL, y);
      y += 16;
      doc.setFont("helvetica", "normal");
      doc.setFontSize(10);
      for (var j = 0; j < list.items.length; j++) {
        if (y > pageH - marginB) { doc.addPage(); y = marginT; }
        var it = list.items[j];
        doc.setDrawColor(60, 56, 50);
        doc.rect(marginL, y - 8, 10, 10);
        if (it.checked) {
          doc.setLineWidth(1);
          doc.line(marginL + 1, y - 3, marginL + 4, y);
          doc.line(marginL + 4, y, marginL + 9, y - 7);
          doc.setLineWidth(0.4);
        }
        var txtLines = doc.splitTextToSize(it.text, W - marginL - marginR - 18);
        doc.setTextColor(it.checked ? 110 : 60, it.checked ? 106 : 56, it.checked ? 96 : 50);
        doc.text(txtLines, marginL + 18, y);
        y += txtLines.length * 12 + 4;
      }
      y += 14;
    }

    // Footer ------------------------------------------------------------
    var totalPages = doc.getNumberOfPages();
    for (var p = 1; p <= totalPages; p++) {
      doc.setPage(p);
      doc.setFont("helvetica", "normal");
      doc.setFontSize(8);
      doc.setTextColor(110, 106, 96);
      doc.text("transitionslab.org \u00B7 generated " + new Date().toISOString().slice(0, 10),
               marginL, pageH - 28);
      doc.text(p + " / " + totalPages, W - marginR, pageH - 28, { align: "right" });
    }
    return doc;
  }

  // ------------------------------------------------------- bootstrap
  function init() {
    enhanceTables();
    enhanceChecklists();
    var steps = groupIntoSteps();
    wireStepper(steps);
    appendExportBlock();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
