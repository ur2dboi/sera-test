# Applying the Christmas Design to seraphinatreasures.com (Shopify Liquid)

Your Vercel site is static HTML; Shopify runs Liquid. There are 3 ways to apply the design —
and everything needed for each is in this repo.

---

## Option A — Upload the complete theme (fastest, recommended)

**File:** `seraphina-christmas-theme.zip` (workspace root, 53 files, `layout/theme.liquid` at zip root)

1. Shopify Admin → **Online Store → Themes**
2. Theme library → **Add theme → Upload zip file** → pick `seraphina-christmas-theme.zip`
3. It installs **unpublished** → click **Customize** to edit, **Preview** (desktop + mobile)
4. Publish when happy (or keep it as a seasonal theme you switch to in November)

### What you get
| Area | Included |
|---|---|
| Home | Hero + garland + snow, category circles, **Christmas Edit** (countdown, ST50 copy, gift cards, how-gifting-works, Dec 18 strip), exclusive necklace, Wear What Moves You, Gift Finder products, best sellers, trust badges, social + comparison table, Crafted to Perfection, newsletter |
| Collection | Filterable gift-finder grid (reads product tags + price), pagination |
| Product page | **Not customized** — uses your existing PDP (`templates/product.liquid` is a passthrough) |
| Cart page / cart drawer | **Not customized** — uses your existing cart |
| Pages | `page.christmas`, `page.about`, `page.faq`, `page.contact` templates |
| System | Search, 404, customer account stubs |

### After uploading (6 settings)
1. **Theme settings → Christmas** → promo code `ST50`, countdown date `2026-12-25`
2. **Header** → choose your `main-menu` navigation
3. **Footer** → add up to 4 menu columns
4. **Hero** → pick/upload the hero image
5. **Products + Gift Finder** → select a collection
6. **Discounts** → create `ST50` (50% off)

### Create the Christmas page
Pages → Add page → Title `Christmas`, Handle `christmas` → sidebar **Theme template → page.christmas** → Save.
Do the same with `page.about`, `page.faq`, `page.contact`, and set `page.christmas` links in the header menu.

### Product tags the Gift Finder uses
`christmas` · `under70` · `gift-ready` (price under $70 is auto-detected too).

---

## Option B — Copy just the Christmas section into your current theme

If you don't want to replace your live theme, copy the same files out of `shopify-theme/`:

1. **Themes → ⋯ → Duplicate** your live theme, then **Edit code** on the duplicate.
2. **Assets → Add a new asset** ×2 → upload `assets/seraphina-christmas.css` and `assets/seraphina-theme.js` (rename to `seraphina-christmas.js` if you prefer).
3. **Snippets → Add a new snippet** → `seraphina-icons` → paste `snippets/seraphina-icons.liquid`.
4. **Sections → Add a new section** → `seraphina-christmas-edit` → paste `sections/seraphina-christmas-edit.liquid`.
5. In `layout/theme.liquid`:
   - in `<head>`: `{{ 'seraphina-christmas.css' | asset_url | stylesheet_tag }}`
   - right after `<body>`: `{% render 'seraphina-icons' %}`
   - before `</body>`: `<script src="{{ 'seraphina-christmas.js' | asset_url }}" defer></script>`
6. **Customize → Home page → Add section → Seraphina Christmas Edit**.
7. Edit heading, promo code, countdown date, card links, spacing in the left panel.

> The section's CSS is scoped by our own class names (`.xmas`, `.gift`, `.how`, …) so it won't fight your theme's styles. If something looks off, your theme's base `h2`/`p` styles may need a reset inside `.xmas-card`.

---

## Option C — Custom Liquid block (5-minute preview only)

Theme Editor → Home page → **Add section → Custom Liquid** → paste the Christmas section HTML with its `<style>` inline.
Good for a quick look; **not** recommended for production (no settings, duplicated CSS, slower pages).

---

## Key HTML → Liquid conversions (already done in the theme)

| Static HTML | Liquid / Shopify |
|---|---|
| `href="shop.html"` | `{{ routes.all_products_collection_url }}` |
| `href="product.html"` | `{{ product.url }}` |
| `href="cart.html"` | `{{ routes.cart_url }}` |
| `href="christmas.html"` | `/pages/christmas` (page template `page.christmas`) |
| Hardcoded product cards | `{% for product in collection.products %}` + `{{ product.price \| money }}` |
| `localStorage` demo cart | `fetch('/cart/add.js')` + `/cart.js` (in `seraphina-theme.js`) |
| Static newsletter/contact forms | `{% form 'customer' %}` / `{% form 'contact' %}` |
| Hotlinked CDN images | `image_url` / `image_tag` filters + Files |
| Hardcoded countdown date | `data-target` from theme settings (`countdown_date`) |

---

## Pre-publish checklist

- [ ] Uploaded/edited on an **unpublished** theme, not live
- [ ] `ST50` discount created in Discounts
- [ ] Header menu points to real collections/pages (no `.html` links)
- [ ] Christmas page created with `page.christmas` template
- [ ] Product tags (`christmas`, `under70`, `gift-ready`) applied for the Gift Finder
- [ ] Hero + category + exclusive images uploaded (not CDN hotlinks)
- [ ] Tested desktop, tablet and mobile (drawer + bottom nav)
- [ ] Snow disabled if you find it distracting (Theme settings → Christmas → Enable snow)
