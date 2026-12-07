# How to Apply the Christmas Design to seraphinatreasures.com (Shopify Liquid)

Your Vercel site (`sera-test`) is **static HTML**. Shopify runs on **Liquid** — you can't upload `index.html` directly. You need to port the design into Shopify **sections + assets**. This guide shows the proper way (recommended) and a quick hack.

> **Golden rule:** Never paste the whole HTML into `theme.liquid`. Port section-by-section so the merchant can edit text/images in the Theme Editor.

---

## 1. Before you touch anything (5 min)

1. Shopify Admin → **Online Store → Themes → ⋯ → Duplicate** your live theme. Work on the duplicate (unpublished).
2. **Online Store → Themes → ⋯ → Edit code** on the duplicate.
3. Keep this guide + your Vercel files open side-by-side.

---

## 2. Map our HTML → Shopify files

| Our Vercel HTML | Shopify file to create |
|---|---|
| All `<style>` CSS | `assets/seraphina-christmas.css` |
| All `<script>` JS | `assets/seraphina-christmas.js` |
| SVG icon sprite | `snippets/seraphina-icons.liquid` |
| Announcement bar | `sections/seraphina-announcement.liquid` |
| Header (nav/cart) | Edit `sections/header.liquid` OR new `sections/seraphina-header.liquid` |
| Hero + garland + snow | `sections/seraphina-hero.liquid` |
| Categories (Necklaces/Earrings/Rings) | `sections/seraphina-categories.liquid` |
| **Christmas Edit** (countdown, ST50, gift cards) | `sections/seraphina-christmas-edit.liquid` ⭐ |
| Exclusive Necklace | `sections/seraphina-exclusive.liquid` |
| Wear What Moves You | `sections/seraphina-wear.liquid` |
| Signature Piece + Gift Finder | `sections/seraphina-products.liquid` |
| Best Sellers | `sections/seraphina-best-sellers.liquid` |
| Trust / Social / Why Choose / Crafted / Newsletter | `sections/seraphina-trust.liquid`, `seraphina-why.liquid`, etc. |
| Footer | Edit `sections/footer.liquid` |
| Mobile bottom nav + toast | `snippets/seraphina-mobile-nav.liquid` |

You don't need all of them on day 1. **Start with the Christmas Edit section** (your screenshot section) to prove the flow, then port the rest.

---

## 3. Step-by-step: port ONE section (Christmas Edit)

### Step A — Extract CSS & JS to assets

1. In Edit code → **Assets → Add a new asset** → name it `seraphina-christmas.css`
2. Copy the `<style>...</style>` contents from `index.html` into it. **Remove** the outer `<style>` tags.
3. Repeat for JS → `assets/seraphina-christmas.js` (remove `<script>` tags).
4. In `layout/theme.liquid`, inside `<head>`, add:

```liquid
{{ 'seraphina-christmas.css' | asset_url | stylesheet_tag }}
```

And before `</body>`:

```liquid
<script src="{{ 'seraphina-christmas.js' | asset_url }}" defer></script>
```

> Tip: Our CSS already uses CSS variables (`--pine`, `--gold`…) — keep them at the top of the CSS file so you can re-theme colors in one place.

### Step B — Create the section file

**Sections → Add a new section** → name it `seraphina-christmas-edit`

Paste the section HTML, but replace hardcoded text/links with Liquid. Example skeleton (full working version is in `shopify-liquid/sections/seraphina-christmas-edit.liquid` in this workspace):

```liquid
{{ 'seraphina-christmas.css' | asset_url | stylesheet_tag }}

<section class="xmas" id="christmas">
  <div class="wrap">
    <div class="xmas-card">
      <div class="xmas-grid">
        <div>
          <p class="eyebrow">{{ section.settings.eyebrow }}</p>
          <h2>{{ section.settings.heading }}</h2>
          <p class="lead">{{ section.settings.subtext }}</p>

          <!-- Countdown: data attribute read by JS -->
          <div class="countdown" data-target="{{ section.settings.countdown_date }}">
            <div><b id="cd-d">--</b><small>Days</small></div>
            <div><b id="cd-h">--</b><small>Hours</small></div>
            <div><b id="cd-m">--</b><small>Mins</small></div>
            <div><b id="cd-s">--</b><small>Secs</small></div>
          </div>

          <div class="code-row">
            <span class="code-pill">CODE: {{ section.settings.promo_code }} — {{ section.settings.promo_text }}
              <button type="button" id="copyCode">Copy</button>
            </span>
          </div>
          <!-- ... perks, CTAs ... -->
        </div>

        <div class="gift-cards">
          <!-- Gift cards link to real collections, NOT .html files -->
          <a class="gift" href="{{ collections['stocking-stuffers'].url | default: routes.all_products_collection_url }}">
            <h4>{{ section.settings.card1_title }}</h4>
            <p>{{ section.settings.card1_text }}</p>
          </a>
          <!-- repeat for card 2, 3 -->
        </div>
      </div>
    </div>
  </div>
</section>

{% schema %}
{
  "name": "Seraphina Christmas Edit",
  "settings": [
    { "type": "text", "id": "eyebrow", "label": "Eyebrow", "default": "New — Holiday Collection" },
    { "type": "text", "id": "heading", "label": "Heading", "default": "The Christmas Edit — Gifts That Glow" },
    { "type": "textarea", "id": "subtext", "label": "Subtext", "default": "Curated treasures for her, for Mom, and for the one who has everything." },
    { "type": "text", "id": "promo_code", "label": "Promo code", "default": "ST50" },
    { "type": "text", "id": "promo_text", "label": "Promo text", "default": "50% OFF" },
    { "type": "text", "id": "countdown_date", "label": "Countdown date (YYYY-MM-DD)", "default": "2026-12-25" }
  ],
  "presets": [{ "name": "Seraphina Christmas Edit" }]
}
{% endschema %}
```

Key Liquid replacements:
- `href="shop.html"` → `href="{{ routes.all_products_collection_url }}"`
- `href="product.html"` → `href="{{ product.url }}"` or `href="/products/{{ product.handle }}"`
- `href="cart.html"` → `href="{{ routes.cart_url }}"`
- `href="christmas.html"` → `href="/pages/christmas"` (create a Page in Shopify) or `href="{{ pages.christmas.url }}"`
- Images: upload to **Content → Files**, then `{{ 'file-name.png' | file_url }}` or use `{{ product.featured_image | image_url: width: 800 }}`

### Step C — Add it to the homepage

1. **Online Store → Themes → Customize** (on your duplicate theme)
2. **Templates → Home page** → **Add section → Seraphina Christmas Edit**
3. Drag it to the position you want (e.g. right after Hero)
4. Edit text/code/date in the left panel — no code needed
5. **Preview** (top-right) → check desktop + mobile
6. **Publish** when ready

---

## 4. Port the other sections (same pattern)

- **Hero:** Replace `<img src="https://...cdn...">` with `{{ section.settings.hero_image | image_url: width: 1200 | image_tag }}` and add an Image Picker setting.
- **Products / Gift Finder:** Loop real products instead of hardcoded cards:

```liquid
{% for product in collection.products limit: 6 %}
  <article class="product">
    <a class="thumb" href="{{ product.url }}">
      <img src="{{ product.featured_image | image_url: width: 600 }}" alt="{{ product.title | escape }}" loading="lazy">
    </a>
    <h3>{{ product.title }}</h3>
    <span class="price">{{ product.price | money }}</span>
    <button class="add" data-name="{{ product.title }}">Add to Cart</button>
  </article>
{% endfor %}
```

  For the Gift Finder filter, use **Shopify Search & Discovery app** (tags like `under-70`, `christmas-pick`) + the same JS filter, or link each filter to a real collection.
- **Countdown JS:** Change the hardcoded `new Date(year,11,25)` to read `data-target` from the section (see sample JS in `shopify-liquid/assets/`).
- **Cart:** Don't build a custom cart page — use Shopify's built-in `{{ routes.cart_url }}` and cart drawer. Our `cart.html` is just a visual sample.
- **Forms (newsletter/contact):** Replace `<form>` with Shopify forms:

```liquid
{% form 'contact' %} ... {% endform %}
{% form 'customer' %} ... {% endform %}  <!-- newsletter -->
```

---

## 5. Quick hack (not recommended, but fastest)

If you just want to test the look in 10 minutes:

1. Theme Editor → Home page → **Add section → Custom liquid**
2. Paste the Christmas section HTML (with inline `<style>` kept inside)
3. Replace `shop.html` links with `/collections/all` etc.
4. Save → Preview

**Downsides:** No Theme Editor settings, duplicated CSS on every page, worse SEO/performance, hard to maintain. Use only as a prototype — port properly with sections above.

---

## 6. Checklist before publishing

- [ ] Theme duplicated & tested on unpublished theme
- [ ] CSS/JS in `assets/`, linked in `theme.liquid`
- [ ] No `href="*.html"` or `href="https://seraphinatreasures.com/..."` left — all routes are Liquid (`routes.*`, `collections.*`, `pages.*`)
- [ ] Images uploaded to Files (not hotlinked CDN URLs)
- [ ] Countdown date + ST50 code editable in Theme Editor
- [ ] Tested desktop + mobile (drawer + bottom nav)
- [ ] Discount code `ST50` created in **Discounts** (50% off)
- [ ] Publish duplicate theme

---

## Files in this workspace

- `shopify-liquid/sections/seraphina-christmas-edit.liquid` — ready-to-paste section (with schema)
- `shopify-liquid/assets/seraphina-christmas.css` — extracted CSS
- `shopify-liquid/assets/seraphina-christmas.js` — extracted JS (countdown reads `data-target`, copy-code, toast)
- `shopify-liquid/snippets/seraphina-icons.liquid` — SVG sprite snippet

Upload them via **Edit code → Add new asset/section/snippet**, then add the section in the Theme Editor.

Need me to convert the *entire* homepage (all 8 sections) to Liquid files next?
