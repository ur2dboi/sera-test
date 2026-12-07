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

The live store runs Liquid, so the HTML cannot be uploaded directly. A complete, uploadable theme
lives in `shopify-theme/` (packaged as `seraphina-christmas-theme.zip` at the repo root).

- **`seraphina-christmas-theme.zip`** — Shopify Admin → Online Store → Themes → Add theme → Upload zip
- **`SHOPIFY-LIQUID-GUIDE.md`** — all three install paths + pre-publish checklist
- **`shopify-theme/`** — 19 sections, 12 templates, assets, snippets, config
  - *Not customized:* product page, cart page, cart drawer (left to the store's existing theme)
  - `sections/seraphina-christmas-edit.liquid` — the Christmas Edit section (countdown, ST50, gift cards)
  - `assets/seraphina-christmas.css` / `assets/seraphina-theme.js` — styles + scripts (incl. Shopify AJAX add-to-cart)
  - `snippets/seraphina-icons.liquid` — inline SVG icon sprite

### Quick install

1. Shopify Admin → **Online Store → Themes → Add theme → Upload zip file** → `seraphina-christmas-theme.zip`
2. Customize the unpublished theme → set promo code + countdown date in **Theme settings → Christmas**
3. Header → choose `main-menu`; Footer → add menu columns; Hero → pick image; Products → pick collection
4. Create the `ST50` discount, and a page with handle `christmas` using template **page.christmas**
5. Preview desktop + mobile, then publish

## Notes

- Product imagery still loads from the Shopify CDN for the static demo; on Shopify use `image_url`/`image_tag` filters with theme files.
- The demo cart (`localStorage`) is for the static sample only — use Shopify's cart drawer / `/cart/add.js` in production.
