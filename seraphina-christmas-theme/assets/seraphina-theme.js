/**
 * Seraphina Christmas — progressive enhancements
 * Loaded as a plain (non-module) script with defer, so it works regardless of
 * the theme's importmap ordering.
 *
 * Responsibilities
 *  1. Countdown timers (data-sera-countdown="YYYY-MM-DD")
 *  2. Copy discount code (data-sera-copy="ST50")
 *  3. Gift Finder filtering (data-sera-filter / data-sera-tags / data-sera-price)
 *  4. Add to cart through the theme's own cart pipeline (Shopify.actions.updateCart)
 *  5. Snow canvas (data-sera-snow), skipped for prefers-reduced-motion
 *
 * Deliberately does NOT render a cart drawer or cart page — the theme owns those.
 */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var promoCode = 'ST50';

  /* ------------------------------------------------------------------ */
  /* Toast (used for copy + cart feedback)                              */
  /* ------------------------------------------------------------------ */
  var toastEl = null;
  var toastTimer = null;

  function ensureToast() {
    if (toastEl) return toastEl;
    toastEl = document.createElement('div');
    toastEl.className = 'sera-toast';
    toastEl.setAttribute('role', 'status');
    toastEl.setAttribute('aria-live', 'polite');
    document.body.appendChild(toastEl);
    return toastEl;
  }

  function toast(message) {
    var el = ensureToast();
    el.textContent = message;
    el.classList.add('is-visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      el.classList.remove('is-visible');
    }, 2600);
  }

  function injectToastStyles() {
    if (document.getElementById('sera-toast-styles')) return;
    var style = document.createElement('style');
    style.id = 'sera-toast-styles';
    style.textContent = [
      '.sera-toast{position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom,0px));',
      'transform:translate(-50%,16px);z-index:9999;max-width:min(92vw,420px);',
      'padding:13px 20px;border-radius:999px;background:#1b4d34;color:#fff;',
      'font:600 13.5px/1.4 Inter,system-ui,sans-serif;text-align:center;',
      'box-shadow:0 12px 30px rgb(0 0 0 / 25%);opacity:0;pointer-events:none;',
      'transition:opacity .25s ease,transform .25s ease}',
      '.sera-toast.is-visible{opacity:1;transform:translate(-50%,0)}',
      '@media (prefers-reduced-motion: reduce){.sera-toast{transition:none}}',
    ].join('');
    document.head.appendChild(style);
  }

  /* ------------------------------------------------------------------ */
  /* 1. Countdown                                                       */
  /* ------------------------------------------------------------------ */
  function startCountdowns() {
    var roots = document.querySelectorAll('[data-sera-countdown]');
    if (!roots.length) return;

    function pad(n) {
      return String(n).padStart(2, '0');
    }

    function tick() {
      var now = new Date();

      roots.forEach(function (root) {
        var raw = root.getAttribute('data-sera-countdown');
        var target = raw ? new Date(raw + 'T00:00:00') : new Date(now.getFullYear(), 11, 25);
        if (isNaN(target.getTime())) target = new Date(now.getFullYear(), 11, 25);

        // Roll forward to next year once the target has passed
        if (now > target) {
          var next = new Date(target.getTime());
          next.setFullYear(target.getFullYear() + 1);
          if (now > next) next.setFullYear(now.getFullYear() + 1);
          target = next;
        }

        var start = new Date(target.getFullYear(), 0, 1);
        var diff = Math.max(0, target - now);

        var d = Math.floor(diff / 86400000);
        var h = Math.floor(diff / 3600000) % 24;
        var m = Math.floor(diff / 60000) % 60;
        var s = Math.floor(diff / 1000) % 60;

        var dEl = root.querySelector('[data-cd="d"]');
        var hEl = root.querySelector('[data-cd="h"]');
        var mEl = root.querySelector('[data-cd="m"]');
        var sEl = root.querySelector('[data-cd="s"]');

        if (dEl) dEl.textContent = d;
        if (hEl) hEl.textContent = pad(h);
        if (mEl) mEl.textContent = pad(m);
        if (sEl) sEl.textContent = pad(s);

        var bar = root.parentNode && root.parentNode.querySelector('[data-cd="bar"]');
        if (bar) {
          var span = target - start;
          var pct = span > 0 ? ((now - start) / span) * 100 : 0;
          bar.style.width = Math.min(100, Math.max(0, pct)).toFixed(1) + '%';
        }
      });
    }

    tick();
    setInterval(tick, 1000);
  }

  /* ------------------------------------------------------------------ */
  /* 2. Copy code                                                       */
  /* ------------------------------------------------------------------ */
  function startCopyButtons() {
    document.addEventListener('click', function (event) {
      var btn = event.target.closest('[data-sera-copy]');
      if (!btn) return;

      var code = btn.getAttribute('data-sera-copy') || promoCode;

      function done() {
        toast('Code ' + code + ' copied — apply it at checkout');
      }

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(code).then(done).catch(function () {
          toast('Your code is ' + code);
        });
      } else {
        toast('Your code is ' + code);
      }
    });
  }

  /* ------------------------------------------------------------------ */
  /* 3. Gift Finder filtering                                           */
  /* ------------------------------------------------------------------ */
  function startGiftFinder() {
    var sections = document.querySelectorAll('.sera-finder');
    if (!sections.length) return;

    sections.forEach(function (section) {
      var buttons = section.querySelectorAll('[data-sera-filter]');
      var cards = section.querySelectorAll('[data-sera-price]');
      var emptyMsg = section.querySelector('[data-sera-empty]');

      function apply(filter) {
        var visible = 0;

        cards.forEach(function (card) {
          /* Filter on data the store actually has: price, compare-at price and
             creation date. No product tags required. */
          var price = parseFloat(card.getAttribute('data-sera-price') || '0');
          var onSale = card.getAttribute('data-sera-on-sale') === 'true';
          var isNew = card.getAttribute('data-sera-new') === 'true';
          var show;

          if (filter === 'all') {
            show = true;
          } else if (filter === 'budget') {
            var budgetBtn = section.querySelector('[data-sera-budget]');
            var budget = budgetBtn ? parseFloat(budgetBtn.getAttribute('data-sera-budget')) : 0;
            show = budget > 0 ? price > 0 && price < budget : true;
          } else if (filter === 'sale') {
            show = onSale;
          } else if (filter === 'new') {
            show = isNew;
          } else {
            show = true;
          }

          card.hidden = !show;
          if (show) visible++;
        });

        if (emptyMsg) emptyMsg.hidden = visible !== 0;

        buttons.forEach(function (b) {
          b.setAttribute('aria-pressed', String(b.getAttribute('data-sera-filter') === filter));
        });
      }

      buttons.forEach(function (btn) {
        btn.addEventListener('click', function () {
          apply(btn.getAttribute('data-sera-filter') || 'all');
        });
      });
    });
  }

  /* ------------------------------------------------------------------ */
  /* 4. Add to cart via the theme's cart pipeline                       */
  /* ------------------------------------------------------------------ */
  function refreshCartBadge() {
    fetch((window.Theme && Theme.routes && Theme.routes.cart_url) || '/cart.js')
      .then(function (r) {
        return r.json();
      })
      .then(function (cart) {
        document.querySelectorAll('[data-cart-count], .cart-bubble__count, cart-icon').forEach(function (node) {
          if (node.tagName === 'CART-ICON' && typeof node.renderCartBubble === 'function') {
            node.renderCartBubble(cart.item_count);
          }
        });

        // This store's custom header (sections/header.liquid) renders its own
        // count badge, so keep it in sync after an add-to-cart.
        document.querySelectorAll('.sf-header__cart-count').forEach(function (badge) {
          badge.textContent = cart.item_count;
        });
      })
      .catch(function () {
        /* Badge refresh is best-effort; the theme also refreshes on its own events. */
      });
  }

  function startAddToCart() {
    document.addEventListener('click', function (event) {
      var btn = event.target.closest('[data-sera-add]');
      if (!btn || btn.disabled) return;

      event.preventDefault();

      var variantId = btn.getAttribute('data-sera-add');
      var title = btn.getAttribute('data-sera-name') || 'Item';
      var original = btn.innerHTML;

      btn.disabled = true;
      btn.innerHTML = 'Adding…';

      // ONE add only. Prefer the theme's own cart action so the Dwell cart
      // drawer / bubble update; fall back to /cart/add.js if it is missing.
      // Previously BOTH ran, so every click added two units.
      var themeActions = window.Shopify && window.Shopify.actions;

      var request;
      try {
        if (themeActions && typeof themeActions.updateCart === 'function') {
          request = Promise.resolve(themeActions.updateCart({ id: Number(variantId), quantity: 1 }));
        } else {
          request = fetch('/cart/add.js', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ items: [{ id: Number(variantId), quantity: 1 }] }),
          }).then(function (res) {
            if (!res.ok) throw new Error('add-to-cart failed');
            return res.json();
          });
        }
      } catch (e) {
        request = Promise.reject(e);
      }

      request
        .then(function () {
          toast(title + ' added to your cart');
          refreshCartBadge();
        })
        .catch(function () {
          toast('Sorry — could not add to cart. Please try again.');
        })
        .then(function () {
          btn.disabled = false;
          btn.innerHTML = original;
        });
    });
  }

  /* ------------------------------------------------------------------ */
  /* 5. Snow                                                            */
  /* ------------------------------------------------------------------ */
  function startSnow() {
    if (reduceMotion) return;

    document.querySelectorAll('[data-sera-snow]').forEach(function (canvas) {
      var ctx = canvas.getContext('2d');
      if (!ctx) return;

      var width = 0;
      var height = 0;
      var flakes = [];
      var density = parseInt(canvas.getAttribute('data-sera-density') || '60', 10) || 60;
      var running = true;

      function resize() {
        var rect = canvas.getBoundingClientRect();
        width = canvas.width = Math.max(1, Math.round(rect.width));
        height = canvas.height = Math.max(1, Math.round(rect.height));

        var count = width < 640 ? Math.round(density / 2) : density;
        flakes = Array.from({ length: count }, function () {
          return {
            x: Math.random() * width,
            y: Math.random() * height,
            r: Math.random() * 2.2 + 0.6,
            speed: Math.random() * 1 + 0.4,
            alpha: Math.random() * 0.6 + 0.3,
            phase: Math.random() * Math.PI * 2,
          };
        });
      }

      function draw() {
        if (!running) return;
        ctx.clearRect(0, 0, width, height);
        ctx.fillStyle = '#fff';

        flakes.forEach(function (f) {
          ctx.globalAlpha = f.alpha;
          ctx.beginPath();
          ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
          ctx.fill();

          f.y += f.speed;
          f.x += Math.sin((f.y + f.phase * 30) / 30) * 0.4;

          if (f.y > height) {
            f.y = -5;
            f.x = Math.random() * width;
          }
        });

        requestAnimationFrame(draw);
      }

      resize();
      window.addEventListener('resize', resize, { passive: true });

      // Stop drawing when scrolled out of view or the tab is hidden.
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            var wasRunning = running;
            running = entry.isIntersecting && !document.hidden;
            if (running && !wasRunning) draw();
          });
        }).observe(canvas);
      }

      draw();
    });
  }

  /* ------------------------------------------------------------------ */
  /* Boot                                                               */
  /* ------------------------------------------------------------------ */
  function boot() {
    injectToastStyles();
    startCountdowns();
    startCopyButtons();
    startGiftFinder();
    startAddToCart();
    startSnow();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot, { once: true });
  } else {
    boot();
  }
})();
