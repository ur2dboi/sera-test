# Seraphina Treasures — Christmas 2026 (Multi-page, Optimized)

Christmas-themed multi-page sample for Seraphina Treasures. All navigation uses **internal relative links** (no routing to the live store). Product images load from the Shopify CDN.

## Pages
| Page | Purpose |
|---|---|
| `index.html` | Home — hero, categories, Christmas Edit, exclusive necklace, Wear What Moves You, Signature Piece, Best Sellers |
| `shop.html` | Shop All — Gift Finder filter (All / Under $70 / Christmas / Gift Ready) |
| `product.html` | Product detail — gallery, qty, gift-wrap, accordions, related |
| `christmas.html` | Christmas Edit dedicated page — countdown, copy-code ST50, gift guide, delivery cutoff |
| `about.html` | Our Story + Crafted to Perfection + Why Choose |
| `faq.html` | FAQ accordion — shipping, tracking, returns, ST50 |
| `contact.html` | Contact form + social |
| `cart.html` | Cart sample — items, summary, ST50 discount |

## Optimized for Mobile & Desktop
- Fluid type with `clamp()`, container `min(1200px, 100% - 48px)`
- Breakpoints: 1024px (tablet), 900px (mobile nav + drawer + bottom nav), 560px (small mobile)
- Mobile: slide-in drawer menu, sticky bottom nav (Home/Shop/Christmas/Cart), 44px+ tap targets, horizontal-scroll filter bar, 2-col products on small screens
- Desktop: sticky header with shadow, hover lifts, 3–4 col grids
- Performance: lazy images, `decoding=async`, `fetchpriority=high` hero, preconnect, SVG sprite (no icon font), reduced-motion support
- Accessibility: focus-visible, ARIA labels, semantic landmarks

## Deploy on Vercel
Import this repo at https://vercel.com/new → Framework: Other → Deploy. Static HTML, no build step.

## Local preview
Open `index.html` or run `npx serve .`
