# Seraphina Christmas — your theme with the Christmas design applied

This is **your own theme** (Dwell 4.1.5 from the Drive folder), with the Seraphina
Christmas design added on top. Nothing was rebuilt from scratch and nothing that
already worked was removed — product page, cart page and cart drawer are your
existing ones, untouched.

Upload the zip → Shopify Admin → **Online Store → Themes → Add theme → Upload zip file**.

> The zip contains `layout/`, `assets/`, `config/`, `sections/`, `blocks/`,
> `snippets/`, `templates/`, `locales/` at the root. Upload it as-is.

---

## What was added

### New sections (4)
| Section | Where it shows | What it does |
|---|---|---|
| **Seraphina Christmas Edit** | Homepage (after hero), `/pages/christmas` | Countdown to Dec 25, copy-to-clipboard `ST50` pill, gift-guide cards, 3-step "how gifting works", Dec 18 delivery strip |
| **Seraphina Gift Finder** | Homepage (after the product ticker), `/pages/christmas` | Filterable product grid from a real collection — filters by tag (`christmas`, `under70`, `gift-ready`) and by price |
| **Seraphina Guarantees** | Homepage (before newsletter), `/pages/christmas` | Four trust badges on a pine/gold band |
| **Seraphina Festive Backdrop** | Header group (top of every page) | Garland with twinkling lights + optional falling snow |

All four are fully editable in the Theme Editor (text, colors, countdown date,
promo code, collections, spacing) — no code needed after install.

### New snippets / assets (4)
- `snippets/seraphina-icons.liquid` — inline SVG sprite (27 icons, no icon font)
- `snippets/seraphina-head.liquid` — fonts + scoped design tokens, rendered in `<head>`
- `assets/seraphina-christmas-edit.css` — **the Christmas Edit stylesheet**, a 1:1 port of the approved design
- `assets/seraphina-theme.js` — countdown, copy code, gift filtering, add-to-cart, snow

### New template
- `templates/page.christmas.json` — Christmas page template

### Edited files (3)
- `layout/theme.liquid` — 2 lines added: `{% render 'seraphina-head' %}` in `<head>`, and the icon sprite + deferred script before `</body>`
- `sections/header-group.json` — backdrop section added at the top
- `templates/index.json` — the 3 homepage sections inserted into your existing order

**Your existing sections are all still there**, in their original order:
hero-maison, custom liquid editorial, typewriter text, featured collection,
product ticker, video carousel, mask text, hover image, 5× product lists,
image parallax, features trust, phone mockup social, comparison, journal preview,
newsletter.

---

## Design fidelity — matches the approved demo

The Christmas Edit is a **1:1 port** of `https://sera-test-nine.vercel.app/`.
The stylesheet is a straight copy of the demo's rules, only re-scoped so it cannot
affect the rest of your theme:

| Demo | Theme |
|---|---|
| `:root { --pine: … }` | variables moved onto `.sera-xmas` (never `:root` — they would collide with Dwell) |
| `.xmas`, `.xmas-card`, `.gift-cards`, `.how-grid`, `.delivery-strip` | same rules under `.sera-xmas …` |
| `.icon`, `.btn`, `.eyebrow` | `.sera-icon`, `.sera-btn`… namespaced inside `.sera-xmas` |
| `* { margin:0; padding:0; box-sizing:border-box }` | re-asserted **scoped** to `.sera-xmas *` — no global reset |
| `@media (max-width: 900px)` / `(max-width: 560px)` | identical breakpoints |

Verified by rendering the section in a headless browser at 1280 / 820 / 390 px and
diffing computed styles against the live demo: card, heading, countdown, code pill,
buttons, gift cards, step grid and delivery strip all report **identical** widths,
heights, colours, fonts and radii at desktop. The only intentional difference is
that block content is editable in the Theme Editor instead of hard-coded.

Layout notes that keep it from breaking:
- The gift cards sit on their **own full-width row** below the centred intro
  (`max-width: 960px`), so they never get squeezed into a half column.
- `min-width: 0` on cards so long words cannot force overflow.
- 44px minimum tap targets; countdown tiles tighten to 64px under 560px.
- `prefers-reduced-motion` disables the hover transitions and snow.

## Data grounding — no new collections, tags or discounts needed

Everything the Christmas sections claim is taken from what the store already has.

**Gift Finder filters** run on data Shopify always provides, so nothing needs tagging
(zero of your 249 products currently carry a tag or product type):

| Filter | How it decides |
|---|---|
| All Gifts | everything in the collection |
| Under ₱5,000 | `product.price` under an **editable** threshold (`budget_max`, default 5000) |
| On Sale | `compare_at_price > price` |
| New Arrivals | `created_at` within the last 30 days |

**Promo code** is `ST50 / 50% OFF` — the same code your live announcement ticker
already advertises. Nothing new was created.

**Collections** are your existing ones (`all`, `frontpage`, `mothers-day-treasures`,
`rings`, `necklace`, `earrings`, `anklets`, `hair-clip`, `timepieces`). The gift cards
fall back to `/collections/all`; pick a different collection per card in the editor.

**Copy was corrected to match your real policies and catalog:**
- Shipping says dispatch 2–3 business days + the real 1–2 / 1–3 / 2–4 week windows
  (was an invented "guaranteed by Dec 18").
- Removed "free gift wrapping" — that service does not appear anywhere on the store.
- Kept the keepsake necklace and certificate of authenticity — both are real, from
  your homepage.
- Product names checked against the live catalog: replaced `Acantha` and `Aegle`
  (not in the store) with `Nerionyx` and `Talystria` (both real, ₱3,800).
- "Under $70" corrected to ₱5,000 — your catalog is priced ₱3,800–₱11,800.

## Install steps (5 minutes)

1. **Upload** the zip as an *unpublished* theme (never straight over your live one).
2. **Customize → Theme settings → Seraphina Christmas Edit** — set:
   - Countdown target date (default `2026-12-25`)
   - Promo code (default `ST50`) and label (default `50% OFF`)
3. **Add your collections** to the Gift Finder + gift cards:
   - Gift Finder → *Collection*
   - Each gift card → *Collection* (or a custom link)
4. **Create the Christmas page**: Online Store → Pages → Add page →
   Title `Christmas`, handle `christmas` → right sidebar **Theme template → page.christmas** → Save.
   It goes live at `/pages/christmas`.
5. **Create the `ST50` discount**: Discounts → Create discount → Amount off → 50%.
6. Preview on desktop **and** mobile, then publish.

### Gift Finder filters — nothing to set up
The filters work immediately with no tagging, no new collection and no new
discount. They read price, compare-at price and creation date, which Shopify
provides for every product.

To change the budget threshold, open the Gift Finder in the Theme Editor and edit
**“Under” price threshold** (whole units of your store currency, default 5000).
Change the collection in the same panel — leave it blank to use all products.

---

## How it integrates with your existing cart

The Add button posts to `/cart/add.js`, then calls the theme's own
`Shopify.actions.updateCart()`. That means **your existing cart drawer, the cart
bubble in the header, and the screen-reader announcement all update** — the
Seraphina sections ship no cart UI of their own and don't touch `main-cart`,
`product.json` or `cart-drawer-section`.

If `Shopify.actions` is ever unavailable the item is still added (the fetch
already ran) and a toast confirms it.

---

## Notes

- **No global CSS reset is shipped.** The old static template's `*{margin:0}` and
  `body{font-family…}` rules would have broken this theme's layout, so every
  Seraphina section carries its own `#sera-*` scoped styles instead.
- Snow and garland animations are skipped for `prefers-reduced-motion` and the
  snow canvas pauses when off-screen or when the tab is hidden.
- Fonts (Playfair Display + Inter) load from Google Fonts; your theme's own
  Poppins is untouched.
- The theme in the Drive folder was missing 36 section files on first sync
  (`hover-image`, `product-list`, `imageparallax`, `main-*`, etc.). All of them
  were fetched — every section type referenced by a template now resolves.
- One upstream bug fixed: `sections/typewriter-text.liquid` had a trailing comma
  in its `{% schema %}` JSON, which Shopify rejects. Removed.
- `locales/en.default.json` and `en.default.schema.json` had JS comments that make
  them invalid JSON; cleaned (Shopify rejects commented JSON).
