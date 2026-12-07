# Seraphina Christmas — Shopify Theme

Complete, uploadable Shopify theme (Liquid) built from the Vercel HTML sample.
All content is editable in the Theme Editor — no code needed after install.

## Install (2 minutes)

1. Download `seraphina-christmas-theme.zip` (workspace root).
2. Shopify Admin → **Online Store → Themes**.
3. Scroll to *Theme library* → **Add theme → Upload zip file**.
4. Upload the zip → it appears as an **unpublished** theme.
5. Click **Customize** to edit, **Preview → desktop / mobile**, then **Publish** when ready.

> The zip contains a `shopify-theme/` folder. If Shopify rejects the zip, unzip it and re-zip the **contents** of `shopify-theme/` so `layout/theme.liquid` sits at the zip root.

## What's included

| Folder | Contents |
|---|---|
| `layout/theme.liquid` | Base layout: fonts, CSS/JS asset links, icon sprite, header/footer, toast |
| `assets/seraphina-christmas.css` | Full design system (~32 KB): pine/red/gold theme, mobile + desktop breakpoints |
| `assets/seraphina-theme.js` | Drawer, sticky header, countdown (`data-target`), copy code, snow, reveal, gift finder, **real Shopify AJAX add-to-cart** |
| `snippets/seraphina-icons.liquid` | Inline SVG sprite (25 icons, no icon font) |
| `snippets/seraphina-mobile-nav.liquid` | Sticky bottom nav (mobile only) |
| `sections/` | 21 sections — see below |
| `templates/` | Home, collection, list-collections, page, page.christmas, page.about, page.faq, page.contact, search, 404, customer stubs |
| `config/` | Theme settings: promo code, countdown date, delivery cutoff, snow toggle, socials |

### Sections
`seraphina-announcement`, `seraphina-header`, `seraphina-hero`, `seraphina-categories`,
`seraphina-christmas-edit`, `seraphina-exclusive`, `seraphina-wear`, `seraphina-products` (Gift Finder),
`seraphina-best-sellers`, `seraphina-trust`, `seraphina-social` (incl. comparison table),
`seraphina-crafted`, `seraphina-newsletter`, `seraphina-footer`, `seraphina-page-hero`,
`seraphina-rich-text`, `seraphina-faq`, `seraphina-contact-form`, `seraphina-collection-grid`.

### Not customized (by request)

- **Product page** — `templates/product.liquid` is a passthrough; keep your theme's existing PDP/sections.
- **Cart page** — `templates/cart.liquid` is a passthrough; keep your existing cart.
- **Cart drawer** — not included. The header cart icon links to `routes.cart_url` and displays `cart.item_count`.

Add-to-cart on the homepage/shop grids still posts to `/cart/add.js` and refreshes the header count, so whatever cart you already run keeps working.

## After install — 6 quick settings

1. **Customize → Theme settings → Christmas** → set promo code (`ST50`) and countdown date.
2. **Header** section → pick your navigation menu (`main-menu`).
3. **Footer** section → add up to 4 menu columns.
4. **Hero** section → upload the hero image (Content → Files first, or pick products' images).
5. **Products + Gift Finder** → choose a collection.
6. **Discounts** → create the `ST50` code (50% off).

## Christmas page

`templates/page.christmas.json` is a page template. Create a page in Shopify:

- Admin → **Online Store → Pages → Add page**
- Title: `Christmas`, Handle: `christmas`
- Right sidebar → **Theme template → page.christmas**
- Save → it's live at `/pages/christmas`

Do the same for `about`, `faq`, `contact` templates.

## Product tags for the Gift Finder

Tag products in Shopify with any of:
- `christmas` → shown under “Christmas Picks”
- `under70` or any price below $70 → “Under $70”
- `gift-ready` → “Gift Ready”

The filter reads `data-tags` (all product tags) and `data-price`, so no extra setup is needed.

## Notes

- Add-to-cart uses `/cart/add.js` and updates the header/bottom-nav cart counts — no custom cart UI.
- Product and cart pages are intentionally left to your existing theme.
- Product images use Shopify's `image_url`/`image_tag` filters (responsive + lazy).
- Newsletter/contact use real `{% form 'customer' %}` / `{% form 'contact' %}`.
- Snow effect respects `prefers-reduced-motion`.
- Test on a **duplicate/unpublished** theme before publishing.
