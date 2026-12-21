/* Report flipbook — turn .report-flipbook into a swipeable page browser.
   Pages: child .report-flipbook__page elements.
   Controls: prev/next buttons and dots in the same container. */
(function(){
  'use strict';
  function qsa(root, sel){return Array.from(root.querySelectorAll(sel));}
  function create(tag, attrs){
    var el = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === 'html') el.innerHTML = attrs[k];
      else if (k === 'class') el.className = attrs[k];
      else el.setAttribute(k, attrs[k]);
    }
    return el;
  }
  var ARROW_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 18 9 12 15 6"/></svg>';
  var ARROW_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>';

  function wire(fb){
    var track = fb.querySelector('.report-flipbook__track');
    if (!track) return;
    var pages = qsa(track, '.report-flipbook__page');
    if (!pages.length) return;
    var idx = 0;
    var total = pages.length;

    // Build controls if they aren't already in the markup.
    var pagesRow = fb.querySelector('.report-flipbook__pages');
    if (!pagesRow) {
      pagesRow = create('div', {'class':'report-flipbook__pages'});
      fb.appendChild(pagesRow);
    } else {
      pagesRow.innerHTML = '';
    }
    var nav = create('div', {'class':'report-flipbook__nav'});
    var prev = create('button', {type:'button','aria-label':'Previous page', html:ARROW_L});
    var next = create('button', {type:'button','aria-label':'Next page', html:ARROW_R});
    nav.appendChild(prev);
    nav.appendChild(next);

    var dots = create('div', {'class':'report-flipbook__pages-dots'});
    pages.forEach(function(_, i){
      var b = create('button', {type:'button','aria-label':'Go to page '+(i+1)});
      b.addEventListener('click', function(){go(i);});
      dots.appendChild(b);
    });
    var counter = create('span', {'class':'report-flipbook__counter'});
    var hint = create('span', {'class':'report-flipbook__hint', html:'Swipe or ←/→'});

    pagesRow.appendChild(nav);
    pagesRow.appendChild(dots);
    pagesRow.appendChild(counter);
    pagesRow.appendChild(hint);

    function render(){
      track.style.transform = 'translateX(' + (-idx * 100) + '%)';
      prev.disabled = idx === 0;
      next.disabled = idx === total - 1;
      counter.textContent = (idx+1) + ' / ' + total;
      qsa(dots, 'button').forEach(function(b, i){
        if (i === idx) b.setAttribute('aria-current','true');
        else b.removeAttribute('aria-current');
      });
    }
    function go(i){
      idx = Math.max(0, Math.min(total-1, i));
      render();
    }
    prev.addEventListener('click', function(){go(idx-1);});
    next.addEventListener('click', function(){go(idx+1);});

    // Keyboard: ← → when the flipbook is focused.
    fb.setAttribute('tabindex','0');
    fb.addEventListener('keydown', function(e){
      if (e.key === 'ArrowLeft') {go(idx-1); e.preventDefault();}
      else if (e.key === 'ArrowRight') {go(idx+1); e.preventDefault();}
    });

    // Touch swipe.
    var startX = null, startY = null, moved = false;
    var stage = fb.querySelector('.report-flipbook__stage') || track;
    stage.addEventListener('touchstart', function(e){
      var t = e.touches[0]; startX = t.clientX; startY = t.clientY; moved = false;
    }, {passive:true});
    stage.addEventListener('touchmove', function(e){
      if (startX == null) return;
      var t = e.touches[0];
      if (Math.abs(t.clientX - startX) > 12) moved = true;
    }, {passive:true});
    stage.addEventListener('touchend', function(e){
      if (startX == null) return;
      var t = (e.changedTouches && e.changedTouches[0]) || null;
      if (t && moved) {
        var dx = t.clientX - startX;
        var dy = t.clientY - startY;
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) {
          if (dx < 0) go(idx+1); else go(idx-1);
        }
      }
      startX = startY = null; moved = false;
    });

    // Click/tap the current page to open a full-screen lightbox.
    stage.addEventListener('click', function(e){
      // Ignore drags.
      if (moved) { moved = false; return; }
      var img = pages[idx] && pages[idx].querySelector('img');
      if (img) openLightbox(img.src, img.alt || '', idx, pages, function(newIdx){
        idx = newIdx; render();
      });
    });

    render();
  }

  // Lightbox: enlarge the current flipbook page, let the viewer pinch-zoom
  // the image itself even though the page body has user-scalable=no.
  var LB = null;
  function openLightbox(src, alt, startIdx, pages, syncIdx){
    if (LB) closeLightbox();
    var curIdx = startIdx;
    LB = create('div', {'class':'report-lightbox', 'role':'dialog', 'aria-label':'Full-size preview'});
    var inner = create('div', {'class':'report-lightbox__inner'});
    var img = create('img', {'class':'report-lightbox__img', 'src':src, 'alt':alt});
    var closeBtn = create('button', {type:'button','class':'report-lightbox__close','aria-label':'Close preview', html:'&times;'});
    var prevBtn  = create('button', {type:'button','class':'report-lightbox__prev','aria-label':'Previous page', html:ARROW_L});
    var nextBtn  = create('button', {type:'button','class':'report-lightbox__next','aria-label':'Next page', html:ARROW_R});
    var hint     = create('p', {'class':'report-lightbox__hint', html:'Pinch or scroll to zoom. Tap × to close.'});
    inner.appendChild(img);
    LB.appendChild(inner);
    LB.appendChild(closeBtn);
    LB.appendChild(prevBtn);
    LB.appendChild(nextBtn);
    LB.appendChild(hint);
    document.body.appendChild(LB);
    document.body.classList.add('report-lightbox-open');

    function show(i){
      curIdx = Math.max(0, Math.min(pages.length-1, i));
      var pimg = pages[curIdx].querySelector('img');
      if (pimg) { img.src = pimg.src; img.alt = pimg.alt || ''; }
      prevBtn.disabled = curIdx === 0;
      nextBtn.disabled = curIdx === pages.length - 1;
      if (syncIdx) syncIdx(curIdx);
    }
    show(curIdx);
    prevBtn.addEventListener('click', function(e){e.stopPropagation(); show(curIdx-1);});
    nextBtn.addEventListener('click', function(e){e.stopPropagation(); show(curIdx+1);});
    closeBtn.addEventListener('click', closeLightbox);
    LB.addEventListener('click', function(e){
      if (e.target === LB || e.target === inner) closeLightbox();
    });
    document.addEventListener('keydown', onKey);
    function onKey(e){
      if (e.key === 'Escape') closeLightbox();
      else if (e.key === 'ArrowLeft') show(curIdx-1);
      else if (e.key === 'ArrowRight') show(curIdx+1);
    }
    LB._onKey = onKey;
  }
  function closeLightbox(){
    if (!LB) return;
    document.removeEventListener('keydown', LB._onKey);
    LB.remove();
    document.body.classList.remove('report-lightbox-open');
    LB = null;
  }

  function init(){
    qsa(document, '.report-flipbook').forEach(wire);
    wireToc();
  }

  // Clickable What's-inside items: each .toc-item has a data-page attr;
  // on click we open the flipbook lightbox at that page.
  function wireToc(){
    var fb = document.querySelector('.report-flipbook');
    if (!fb) return;
    var pages = qsa(fb, '.report-flipbook__page');
    if (!pages.length) return;
    qsa(document, '.toc-item').forEach(function(btn){
      btn.addEventListener('click', function(ev){
        ev.preventDefault();
        var p = parseInt(btn.getAttribute('data-page'), 10) || 1;
        var startIdx = Math.max(0, Math.min(pages.length - 1, p - 1));
        var img = pages[startIdx].querySelector('img');
        if (img) openLightbox(img.src, img.alt || '', startIdx, pages, function(){});
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
