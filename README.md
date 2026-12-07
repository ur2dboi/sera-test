# Seraphina Treasures — Christmas Template + Shopify Liquid Port

Christmas-themed sample template built from seraphinatreasures.com — original content preserved,
new Christmas sections added, mobile + desktop optimized, all routing internal.

## Static site (Vercel)

Import this repo into Vercel (Framework: Other, no build step). Entry point: `index.html`.

| Page | Purpose |
|---|---|
| `index.html` | Home — hero, Christmas Edit, categories, signature products, best sellers |
| `shop.html` | Shop All + Gift Finder filter |
| `product.html` | Product detail (gallery, qty, gift wrap, accordions) |
| `christmas.html` | Dedicated Christmas Edit page |
| `about.html` | Our Story + craftsmanship |
| `faq.html` | FAQ accordions |
| `contact.html` | Contact form |
| `cart.html` | Cart sample with ST50 summary |

`generate_site.py` regenerates all 8 pages (`python3 generate_site.py`).

## Shopify (seraphinatreasures.com)

The live store runs Liquid, so the HTML cannot be uploaded directly. Port it as sections + assets.

- **`SHOPIFY-LIQUID-GUIDE.md`** — step-by-step migration guide + pre-publish checklist
- **`shopify-liquid/sections/seraphina-christmas-edit.liquid`** — ready-to-upload section with full Theme Editor schema
- **`shopify-liquid/assets/seraphina-christmas.css`** / **`.js`** — extracted styles + scripts (countdown reads `data-target`, Shopify AJAX cart note included)
- **`shopify-liquid/snippets/seraphina-icons.liquid`** — inline SVG icon sprite

### Quick install

1. Duplicate the live theme (never edit live directly).
2. **Edit code** → add the 2 assets, 1 snippet, 1 section from `shopify-liquid/`.
3. In `layout/theme.liquid` `<head>`: `{{ 'seraphina-christmas.css' | asset_url | stylesheet_tag }}`
4. Before `</body>`: `{% render 'seraphina-icons' %}` and
   `<script src="{{ 'seraphina-christmas.js' | asset_url }}" defer></script>`
5. Theme Editor → Home page → **Add section → Seraphina Christmas Edit** → set text, promo code, countdown date.
6. Create the `ST50` discount in **Discounts** (50% off), preview on desktop + mobile, then publish.

## Notes

- Product imagery still loads from the Shopify CDN for the static demo; on Shopify use `image_url`/`image_tag` filters with theme files.
- The demo cart (`localStorage`) is for the static sample only — use Shopify's cart drawer / `/cart/add.js` in production.
