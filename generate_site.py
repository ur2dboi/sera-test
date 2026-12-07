#!/usr/bin/env python3
"""Generate optimized multi-page Seraphina Christmas site (internal routing only)."""
import os

OUT = "/home/user"

CSS = r"""
:root{--pine:#0e2a1d;--pine2:#143d2a;--pine3:#1b4d34;--red:#8a1c2e;--red2:#b4233a;--red-dark:#6e1423;--gold:#c9a86a;--gold2:#e8cfa0;--gold-dark:#a8843f;--cream:#fffaf0;--ivory:#f8f3e8;--ink:#1a1a18;--muted:#6b655c;--line:#e8ddc8;--shadow:0 20px 50px rgba(14,42,29,.14);--shadow-sm:0 10px 28px rgba(14,42,29,.10)}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:'Inter',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--cream);color:var(--ink);line-height:1.6;overflow-x:hidden;-webkit-font-smoothing:antialiased;padding-bottom:0}
img{display:block;max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
button{font-family:inherit;cursor:pointer}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px;border-radius:6px}
.serif{font-family:'Playfair Display',Georgia,serif}
.wrap{width:min(1200px,100% - 48px);margin:0 auto}
@media(max-width:560px){.wrap{width:calc(100% - 32px)}}
.icon{width:20px;height:20px;flex:none;display:inline-block;vertical-align:middle}
.icon-lg{width:26px;height:26px}.icon-sm{width:16px;height:16px}
.eyebrow{display:inline-flex;align-items:center;gap:8px;letter-spacing:.24em;text-transform:uppercase;font-size:11px;font-weight:800;color:var(--gold-dark)}
.eyebrow .icon{width:15px;height:15px}
.ornament{display:flex;align-items:center;gap:12px;justify-content:center;margin:14px auto 8px;color:var(--gold-dark);max-width:220px}
.ornament::before,.ornament::after{content:"";height:1px;flex:1;background:linear-gradient(90deg,transparent,var(--gold))}
.ornament::after{background:linear-gradient(90deg,var(--gold),transparent)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:14px 26px;border-radius:999px;font-weight:700;font-size:14px;border:1px solid transparent;transition:transform .25s,box-shadow .25s,background .25s;min-height:48px}
.btn .icon{width:17px;height:17px}
.btn-gold{background:linear-gradient(135deg,var(--gold2),var(--gold) 55%,var(--gold-dark));color:#231a08;box-shadow:0 10px 24px rgba(201,168,106,.35)}
.btn-gold:hover{transform:translateY(-2px)}
.btn-outline{border-color:rgba(255,255,255,.6);color:#fff;background:rgba(255,255,255,.08)}
.btn-outline:hover{background:#fff;color:var(--pine)}
.btn-dark{background:var(--pine);color:#fff}.btn-dark:hover{background:var(--pine3);transform:translateY(-2px)}
.btn-red{background:var(--red);color:#fff}.btn-red:hover{background:var(--red2)}
.btn-block{width:100%}
/* Announcement */
.announce{background:linear-gradient(90deg,var(--red-dark),var(--red) 40%,var(--red-dark));color:#ffe9b8;overflow:hidden}
.announce-track{display:flex;gap:44px;white-space:nowrap;animation:marquee 24s linear infinite;padding:10px 0;font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700}
.announce-track span{display:inline-flex;align-items:center;gap:10px}
.announce-track .icon{width:14px;height:14px;color:var(--gold2)}
.announce-track b{color:#fff;background:rgba(255,255,255,.16);padding:2px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.35)}
@keyframes marquee{from{transform:translateX(0)}to{transform:translateX(-50%)}}
/* Header */
header{position:sticky;top:0;z-index:60;background:rgba(255,250,240,.97);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);transition:box-shadow .3s}
header.scrolled{box-shadow:0 8px 30px rgba(14,42,29,.10)}
.header-inner{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 0;min-height:68px}
.logo{text-align:center;line-height:1;flex:none}
.logo .mark{font-family:'Playfair Display',Georgia,serif;font-size:clamp(20px,3vw,27px);font-weight:700;letter-spacing:.14em;color:var(--pine)}
.logo .mark em{color:var(--red);font-style:normal}
.logo small{display:block;letter-spacing:.4em;font-size:9px;font-weight:800;color:var(--gold-dark);margin-top:3px}
nav.main{display:flex;gap:20px;align-items:center;font-size:13.5px;font-weight:600;flex-wrap:wrap;justify-content:center}
nav.main a{padding:8px 2px;border-bottom:2px solid transparent;transition:.2s;min-height:44px;display:inline-flex;align-items:center}
nav.main a:hover,nav.main a.active{color:var(--red);border-color:var(--gold)}
nav.main a.hot{color:var(--red);display:inline-flex;align-items:center;gap:6px}
nav.main a.hot .icon{width:14px;height:14px}
.header-actions{display:flex;gap:8px;align-items:center;flex:none}
.icon-btn{width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:#fff;display:grid;place-items:center;position:relative;color:var(--pine);transition:.2s}
.icon-btn:hover{border-color:var(--gold);background:var(--ivory)}
.icon-btn .icon{width:18px;height:18px}
.icon-btn .count{position:absolute;top:-4px;right:-4px;background:var(--red);color:#fff;font-size:10px;font-weight:800;width:18px;height:18px;border-radius:50%;display:grid;place-items:center}
.hamburger{display:none}
.drawer-overlay{display:none;position:fixed;inset:0;background:rgba(10,25,18,.5);z-index:70}
.drawer-overlay.show{display:block}
.drawer{position:fixed;top:0;left:0;bottom:0;width:min(320px,85vw);background:var(--cream);z-index:80;transform:translateX(-105%);transition:transform .35s;padding:22px;overflow:auto;box-shadow:var(--shadow)}
.drawer.open{transform:none}
.drawer a{display:flex;align-items:center;gap:10px;padding:14px 10px;border-bottom:1px solid var(--line);font-weight:600;min-height:48px}
.drawer a.hot{color:var(--red)}
.drawer .icon{width:18px;height:18px;color:var(--gold-dark)}
/* Garland + Hero */
.garland-wrap{position:relative;z-index:3;padding-top:8px}
.garland-wire{display:block;width:100%;height:22px}
.garland{display:flex;justify-content:space-around;margin-top:-14px}
.garland i{width:9px;height:9px;border-radius:50%;display:block;box-shadow:0 0 12px 3px currentColor;animation:twinkle 1.6s ease-in-out infinite}
.garland i:nth-child(3n){color:#ffd166}.garland i:nth-child(3n+1){color:#ff6b81}.garland i:nth-child(3n+2){color:#7CFC9A}
.garland i:nth-child(2n){animation-delay:.4s}.garland i:nth-child(4n){animation-delay:.8s}
@keyframes twinkle{0%,100%{opacity:.55;transform:scale(.85)}50%{opacity:1;transform:scale(1.15)}}
.hero{background:radial-gradient(900px 500px at 85% 10%,rgba(201,168,106,.35),transparent 60%),radial-gradient(700px 500px at 10% 90%,rgba(180,35,58,.35),transparent 60%),linear-gradient(160deg,var(--pine) 0%,var(--pine2) 55%,#0a1f16 100%);color:#fff;position:relative;overflow:hidden}
#snow{position:absolute;inset:0;pointer-events:none;z-index:2;width:100%;height:100%}
.hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(24px,4vw,48px);align-items:center;padding:clamp(36px,5vw,56px) 0 clamp(48px,6vw,72px);position:relative;z-index:3}
.hero h1{font-family:'Playfair Display',Georgia,serif;font-size:clamp(38px,6vw,72px);line-height:.95;font-weight:700;margin-top:10px}
.hero h1 em{color:var(--gold2);font-style:italic}
.hero .tagline{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:clamp(19px,2.6vw,28px);color:#f3e2b8;margin:14px 0 18px}
.hero p.lead{color:rgba(255,255,255,.82);max-width:540px;font-size:clamp(15px,1.8vw,16.5px)}
.hero-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.hero-badges{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}
.hero-badges span{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;padding:9px 13px;border-radius:999px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08)}
.hero-badges .icon{width:15px;height:15px;color:var(--gold2)}
.hero-img{position:relative}
.hero-img .frame{border-radius:28px;overflow:hidden;border:1px solid rgba(232,207,160,.5);box-shadow:0 30px 70px rgba(0,0,0,.45);background:linear-gradient(160deg,#2a5a40,#8a1c2e);aspect-ratio:4/5}
.hero-img img{width:100%;height:100%;object-fit:cover}
.hero-img .ribbon{position:absolute;left:14px;bottom:14px;right:14px;background:rgba(255,250,240,.97);color:var(--pine);border-radius:16px;padding:13px 15px;display:flex;justify-content:space-between;align-items:center;gap:12px;box-shadow:var(--shadow-sm)}
.hero-img .ribbon b{font-family:'Playfair Display',Georgia,serif;font-size:17px;display:flex;align-items:center;gap:8px}
.hero-img .ribbon b .icon{color:var(--red)}
.hero-img .ribbon small{display:block;color:var(--muted);font-size:12px}
.price-tag{background:var(--red);color:#fff;padding:8px 13px;border-radius:999px;font-weight:800;font-size:13px;white-space:nowrap}
.tree-deco{position:absolute;right:-6px;top:-16px;width:100px;z-index:4;filter:drop-shadow(0 10px 20px rgba(0,0,0,.35))}
/* Page hero (inner pages) */
.page-hero{background:linear-gradient(160deg,var(--pine),var(--pine2));color:#fff;padding:56px 0 48px;position:relative;overflow:hidden;text-align:center}
.page-hero h1{font-family:'Playfair Display',Georgia,serif;font-size:clamp(32px,5vw,54px);line-height:1.05;margin-top:10px}
.page-hero h1 em{color:var(--gold2)}
.page-hero p{color:rgba(255,255,255,.82);max-width:640px;margin:14px auto 0}
.breadcrumb{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;font-size:13px;color:rgba(255,255,255,.75);margin-bottom:8px}
.breadcrumb a{color:var(--gold2);font-weight:700}
.breadcrumb a:hover{text-decoration:underline}
/* Categories */
.cats{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;padding:56px 0 10px}
.cat{text-align:center;transition:transform .3s}
.cat:hover{transform:translateY(-4px)}
.cat .circle{width:min(170px,52vw);height:min(170px,52vw);border-radius:50%;margin:0 auto 14px;overflow:hidden;border:4px solid #fff;box-shadow:0 14px 30px rgba(14,42,29,.18),0 0 0 1px var(--line);background:linear-gradient(160deg,var(--gold2),var(--red))}
.cat img{width:100%;height:100%;object-fit:cover}
.cat h3{font-family:'Playfair Display',Georgia,serif;font-size:22px;color:var(--pine)}
.cat p{font-size:13px;color:var(--muted)}
/* Christmas */
.xmas{background:linear-gradient(180deg,#fff 0%,#fff7e8 100%);padding:64px 0 36px}
.xmas-card{background:linear-gradient(135deg,var(--red-dark),var(--red) 55%,#7a1626);color:#fff;border-radius:30px;padding:clamp(24px,4vw,40px);box-shadow:var(--shadow);position:relative;overflow:hidden}
.xmas-card::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.14) 1px,transparent 1px);background-size:22px 22px;opacity:.5}
.xmas-card::after{content:"";position:absolute;right:-70px;top:-70px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,rgba(232,207,160,.45),transparent 70%)}
.xmas-grid{display:block;position:relative;z-index:2;text-align:center;max-width:960px;margin:0 auto}
.xmas h2{font-family:'Playfair Display',Georgia,serif;font-size:clamp(30px,4.5vw,52px);line-height:1.05;margin-top:10px}
.xmas h2 em{color:var(--gold2)}
.xmas .lead{color:rgba(255,255,255,.88);margin:14px auto 0;max-width:640px;font-size:clamp(15px,1.8vw,17px)}
.countdown{display:flex;gap:10px;margin:24px 0 6px;flex-wrap:wrap;justify-content:center}
.countdown div{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:16px;padding:12px 14px;text-align:center;min-width:74px}
.countdown b{font-size:26px;display:block;line-height:1;font-variant-numeric:tabular-nums}
.countdown small{font-size:10px;letter-spacing:.16em;text-transform:uppercase;opacity:.85}
.count-progress{height:6px;background:rgba(255,255,255,.18);border-radius:999px;overflow:hidden;margin:14px auto 18px;max-width:440px}
.count-progress i{display:block;height:100%;background:linear-gradient(90deg,var(--gold2),var(--gold));border-radius:999px}
.code-row{display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;font-size:13.5px;color:rgba(255,255,255,.85)}
.code-pill{display:inline-flex;align-items:center;gap:8px;background:#fff;color:var(--red-dark);font-weight:800;letter-spacing:.1em;padding:8px 12px;border-radius:999px;border:1px dashed var(--gold);flex-wrap:wrap}
.code-pill button{border:none;background:var(--pine);color:#fff;border-radius:999px;padding:6px 11px;font-size:11px;font-weight:800;display:inline-flex;align-items:center;gap:5px;min-height:32px}
.code-pill button .icon{width:12px;height:12px}
.xmas-perks{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px;justify-content:center}
.xmas-perks span{display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:700;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.25);padding:9px 13px;border-radius:999px}
.xmas-perks .icon{width:15px;height:15px;color:var(--gold2)}
.gift-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:36px;text-align:left}
.gift{background:#fff;color:var(--ink);border-radius:22px;padding:26px 24px;border-top:5px solid var(--gold);transition:transform .3s,box-shadow .3s;display:flex;flex-direction:column;min-width:0}
.gift:hover{transform:translateY(-5px);box-shadow:0 18px 36px rgba(0,0,0,.22)}
.gift:nth-child(2){border-color:var(--pine3)}.gift:nth-child(3){border-color:var(--red)}
.gift .gift-ic{width:52px;height:52px;border-radius:16px;background:var(--ivory);display:grid;place-items:center;color:var(--red);margin-bottom:14px}
.gift .gift-ic .icon{width:25px;height:25px}
.gift h4{font-family:'Playfair Display',Georgia,serif;font-size:21px;color:var(--pine);line-height:1.2}
.gift p{font-size:14px;color:var(--muted);margin:8px 0 16px;flex:1;line-height:1.55}
.gift .gift-link{font-weight:800;font-size:13.5px;color:var(--red);display:inline-flex;align-items:center;gap:6px;min-height:44px}
.gift .gift-link .icon{width:15px;height:15px}
.how-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
.how{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;display:flex;gap:16px;align-items:flex-start;box-shadow:var(--shadow-sm)}
.how .step-ic{width:52px;height:52px;flex:none;border-radius:50%;background:linear-gradient(135deg,var(--pine),var(--pine3));color:var(--gold2);display:grid;place-items:center}
.how .step-ic .icon{width:24px;height:24px}
.how h4{font-size:15px;color:var(--pine)}.how p{font-size:13px;color:var(--muted)}
.how .step-no{font-size:11px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--gold-dark)}
.delivery-strip{margin-top:16px;background:var(--pine);color:#fff;border-radius:20px;padding:20px 22px;display:flex;align-items:center;gap:16px;flex-wrap:wrap;box-shadow:var(--shadow-sm)}
.delivery-strip .icon-lg{color:var(--gold2)}
.delivery-strip b{font-family:'Playfair Display',Georgia,serif;font-size:18px}
.delivery-strip p{font-size:13.5px;color:rgba(255,255,255,.8)}
.delivery-strip .spacer{flex:1}
/* Exclusive */
.exclusive{padding:48px 0 64px;text-align:center;background:var(--ivory)}
.exclusive .box{max-width:840px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:28px;padding:clamp(24px,4vw,40px);box-shadow:var(--shadow)}
.gift-badge{display:inline-flex;align-items:center;gap:8px;background:#fdf0f2;color:var(--red);font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:8px 14px;border-radius:999px;border:1px solid #f3c6cd}
.exclusive img{width:100%;max-height:420px;object-fit:cover;border-radius:18px;background:linear-gradient(160deg,var(--gold2),#e8dcc3);margin-top:20px}
blockquote{font-family:'Playfair Display',Georgia,serif;font-size:clamp(23px,3.4vw,36px);font-style:italic;color:var(--pine);margin:18px 0;line-height:1.25}
blockquote em{color:var(--red)}
/* Sections */
.section{padding:64px 0}
.section-head{text-align:center;max-width:720px;margin:0 auto 32px}
.section-head h2{font-family:'Playfair Display',Georgia,serif;font-size:clamp(28px,4vw,44px);color:var(--pine);line-height:1.1;margin-top:10px}
.section-head p{color:var(--muted);margin-top:10px}
.wear-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.wear-card{position:relative;border-radius:22px;overflow:hidden;aspect-ratio:4/5;background:linear-gradient(160deg,var(--pine3),var(--red));box-shadow:0 16px 36px rgba(14,42,29,.16)}
.wear-card img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.wear-card:hover img{transform:scale(1.06)}
.wear-card .overlay{position:absolute;inset:auto 0 0 0;padding:22px;background:linear-gradient(transparent,rgba(10,25,18,.9));color:#fff}
.wear-card .overlay h3{font-family:'Playfair Display',Georgia,serif;font-size:22px}
.wear-card .overlay a{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--gold2);border-bottom:1px solid var(--gold);min-height:32px}
.wear-card .overlay a .icon{width:14px;height:14px}
/* Filter + Products */
.filter-bar{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-bottom:26px}
.filter-bar button{border:1px solid var(--line);background:#fff;padding:10px 16px;border-radius:999px;font-weight:700;font-size:13px;color:var(--pine);display:inline-flex;align-items:center;gap:7px;transition:.2s;min-height:44px}
.filter-bar button .icon{width:15px;height:15px}
.filter-bar button:hover{border-color:var(--gold)}
.filter-bar button.active{background:var(--pine);color:#fff;border-color:var(--pine)}
.products{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.product{background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden;transition:transform .3s,box-shadow .3s,border-color .3s}
.product:hover{transform:translateY(-6px);box-shadow:var(--shadow);border-color:var(--gold)}
.product.hidden{display:none}
.product .thumb{aspect-ratio:3/4;background:linear-gradient(160deg,#f3e8d3,#e8dcc3);position:relative;overflow:hidden;display:block}
.product .thumb img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.product:hover .thumb img{transform:scale(1.05)}
.badge{position:absolute;top:12px;left:12px;background:var(--red);color:#fff;font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:7px 11px;border-radius:999px;display:inline-flex;align-items:center;gap:6px}
.badge .icon{width:12px;height:12px}
.badge.gold{background:linear-gradient(135deg,var(--gold2),var(--gold));color:#231a08}
.product .body{padding:18px}
.product h3{font-family:'Playfair Display',Georgia,serif;font-size:20px;color:var(--pine)}
.product .meta{font-size:12.5px;color:var(--muted);margin:4px 0 12px;display:flex;align-items:center;gap:6px}
.product .meta .icon{width:13px;height:13px;color:var(--gold-dark)}
.product .row{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.price{font-weight:800;font-size:18px;color:var(--red)}
.add{border:none;background:var(--pine);color:#fff;padding:11px 16px;border-radius:999px;font-weight:700;font-size:13px;display:inline-flex;align-items:center;gap:7px;transition:.2s;min-height:44px}
.add .icon{width:15px;height:15px}
.add:hover{background:var(--red)}.add.added{background:var(--pine3)}
/* Best */
.best{background:var(--pine);color:#fff;padding:64px 0;position:relative;overflow:hidden}
.best::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1px);background-size:24px 24px}
.best .wrap{position:relative;z-index:2}
.best .section-head h2{color:#fff}.best .section-head p{color:rgba(255,255,255,.75)}
.best-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.best-card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;overflow:hidden;transition:transform .3s}
.best-card:hover{transform:translateY(-5px)}
.best-card .thumb{aspect-ratio:1/1;background:linear-gradient(160deg,#2a5a40,#8a1c2e)}
.best-card img{width:100%;height:100%;object-fit:cover}
.best-card .body{padding:18px;display:flex;justify-content:space-between;align-items:center;gap:12px}
.best-card h3{font-family:'Playfair Display',Georgia,serif;font-size:20px;display:flex;align-items:center;gap:8px}
.best-card h3 .icon{color:var(--gold2);width:16px;height:16px}
.best-card small{color:rgba(255,255,255,.7)}
/* Trust */
.trust{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:48px 0}
.trust>div{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px 18px;text-align:center;transition:transform .3s,box-shadow .3s}
.trust>div:hover{transform:translateY(-4px);box-shadow:var(--shadow-sm)}
.trust .ic{width:56px;height:56px;margin:0 auto 12px;border-radius:50%;background:linear-gradient(135deg,#fdf6e3,var(--ivory));border:1px solid var(--line);display:grid;place-items:center;color:var(--red)}
.trust .ic .icon{width:25px;height:25px}
.trust h4{font-size:15px;color:var(--pine)}.trust p{font-size:13px;color:var(--muted);margin-top:4px}
/* Split panels */
.split{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:stretch}
.panel{background:#fff;border:1px solid var(--line);border-radius:24px;padding:clamp(22px,3vw,32px)}
.panel.dark{background:linear-gradient(160deg,var(--pine),var(--pine2));color:#fff;border:none;position:relative;overflow:hidden}
.panel.dark::after{content:"";position:absolute;right:-50px;bottom:-50px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle,rgba(232,207,160,.35),transparent 70%)}
.panel h2{font-family:'Playfair Display',Georgia,serif;font-size:clamp(24px,3vw,30px);color:var(--pine);line-height:1.15;margin-top:10px}
.panel.dark h2{color:#fff}
.panel p{color:var(--muted);margin:10px 0 18px}.panel.dark p{color:rgba(255,255,255,.8)}
.social-btns{display:flex;gap:12px;flex-wrap:wrap;position:relative;z-index:2}
.social-btns a{display:inline-flex;align-items:center;gap:9px;padding:12px 18px;border-radius:999px;font-weight:700;font-size:14px;border:1px solid var(--line);background:var(--cream);color:var(--pine);min-height:48px}
.social-btns .icon{width:18px;height:18px}
.vs-table{width:100%;border-collapse:collapse;font-size:14px;margin-top:8px}
.vs-table th,.vs-table td{padding:12px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.vs-table th{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.vs-table td{display:flex;gap:8px;align-items:flex-start}
.vs-table .us{font-weight:700;color:var(--pine)}.vs-table .them{color:#9a938a}
.vs-table .icon{width:16px;height:16px;flex:none;margin-top:2px}
.vs-table .ok{color:var(--pine3)}.vs-table .no{color:var(--red2)}
.vs-badge{display:inline-block;background:var(--pine);color:#fff;font-size:10px;font-weight:800;letter-spacing:.1em;padding:4px 8px;border-radius:999px;text-transform:uppercase}
.vs-badge.red{background:var(--red)}
/* Crafted */
.crafted-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.craft{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;transition:transform .3s,box-shadow .3s}
.craft:hover{transform:translateY(-4px);box-shadow:var(--shadow-sm)}
.craft .craft-ic{width:52px;height:52px;border-radius:16px;background:linear-gradient(135deg,#fdf6e3,var(--ivory));border:1px solid var(--line);display:grid;place-items:center;color:var(--gold-dark);margin-bottom:14px}
.craft .craft-ic .icon{width:24px;height:24px}
.craft h3{font-size:16px;color:var(--pine);margin-bottom:8px}.craft p{font-size:13.5px;color:var(--muted)}
.craft a{display:inline-flex;align-items:center;gap:6px;margin-top:14px;font-size:12.5px;font-weight:800;color:var(--red);letter-spacing:.06em;text-transform:uppercase;min-height:32px}
.craft a .icon{width:14px;height:14px}
/* Newsletter */
.newsletter{background:linear-gradient(135deg,var(--red-dark),var(--red));color:#fff;border-radius:28px;padding:clamp(28px,4vw,44px);text-align:center;box-shadow:var(--shadow);position:relative;overflow:hidden}
.newsletter::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.12) 1px,transparent 1px);background-size:22px 22px}
.newsletter>*{position:relative;z-index:2}
.newsletter .news-ic{width:60px;height:60px;margin:0 auto 14px;border-radius:50%;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);display:grid;place-items:center;color:var(--gold2)}
.newsletter .news-ic .icon{width:28px;height:28px}
.newsletter h2{font-family:'Playfair Display',Georgia,serif;font-size:clamp(26px,4vw,40px)}
.newsletter p{color:rgba(255,255,255,.85);max-width:560px;margin:10px auto 22px}
.news-form{display:flex;gap:10px;max-width:520px;margin:0 auto}
.news-form input{flex:1;padding:14px 18px;border-radius:999px;border:none;font-size:15px;outline:none;min-width:0;min-height:48px}
.news-form button{padding:14px 24px;border-radius:999px;border:none;background:linear-gradient(135deg,var(--gold2),var(--gold));font-weight:800;color:#231a08;display:inline-flex;align-items:center;gap:8px;min-height:48px}
.news-form button .icon{width:16px;height:16px}
.news-msg{margin-top:12px;font-size:13.5px;color:#ffe9b8;min-height:20px}
/* Footer */
footer{background:#0a1f16;color:rgba(255,255,255,.8);padding:48px 0 28px;margin-top:64px}
.footer-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px}
footer h4{color:#fff;font-family:'Playfair Display',Georgia,serif;font-size:18px;margin-bottom:12px;display:flex;align-items:center;gap:8px}
footer h4 .icon{color:var(--gold2);width:16px;height:16px}
footer a{display:block;font-size:14px;padding:6px 0;min-height:32px}
footer a:hover{color:var(--gold2)}
.footer-bottom{border-top:1px solid rgba(255,255,255,.12);margin-top:32px;padding-top:20px;display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;font-size:13px}
.footer-bottom span{display:inline-flex;align-items:center;gap:7px}
.footer-bottom .icon{width:14px;height:14px;color:var(--gold2)}
/* Toast + mobile bottom nav */
.toast{position:fixed;left:50%;bottom:88px;transform:translate(-50%,80px);background:var(--pine);color:#fff;padding:14px 20px;border-radius:999px;font-weight:700;font-size:14px;display:flex;align-items:center;gap:10px;box-shadow:0 20px 40px rgba(0,0,0,.3);z-index:100;transition:transform .4s,opacity .4s;opacity:0;max-width:calc(100vw - 32px);text-align:center}
.toast.show{transform:translate(-50%,0);opacity:1}
.toast .icon{color:var(--gold2)}
.mobile-nav{display:none;position:fixed;left:0;right:0;bottom:0;z-index:65;background:rgba(255,250,240,.98);backdrop-filter:blur(10px);border-top:1px solid var(--line);padding:8px 10px calc(8px + env(safe-area-inset-bottom))}
.mobile-nav .row{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.mobile-nav a{display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;font-weight:700;color:var(--pine);padding:8px 4px;border-radius:14px;min-height:56px;justify-content:center;position:relative}
.mobile-nav a .icon{width:21px;height:21px}
.mobile-nav a.active{background:var(--ivory);color:var(--red)}
.mobile-nav a .count{position:absolute;top:4px;right:calc(50% - 20px);background:var(--red);color:#fff;font-size:10px;font-weight:800;min-width:18px;height:18px;border-radius:999px;display:grid;place-items:center;padding:0 5px}
/* Product detail / forms / FAQ / cart */
.pdp{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,4vw,48px);align-items:start;padding:48px 0}
.pdp-gallery .main-img{border-radius:24px;overflow:hidden;aspect-ratio:3/4;background:linear-gradient(160deg,#f3e8d3,#e8dcc3);border:1px solid var(--line)}
.pdp-gallery img{width:100%;height:100%;object-fit:cover}
.pdp-gallery .thumbs{display:flex;gap:10px;margin-top:12px}
.pdp-gallery .thumbs button{width:72px;height:72px;border-radius:14px;overflow:hidden;border:2px solid var(--line);padding:0;background:#fff}
.pdp-gallery .thumbs button.active{border-color:var(--gold)}
.pdp-gallery .thumbs img{width:100%;height:100%;object-fit:cover}
.pdp-info h1{font-family:'Playfair Display',Georgia,serif;font-size:clamp(30px,4vw,44px);color:var(--pine);line-height:1.1}
.pdp-price{font-size:28px;font-weight:800;color:var(--red);margin:12px 0}
.pdp-price s{color:var(--muted);font-size:18px;font-weight:600}
.qty-row{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:18px 0}
.qty{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:999px;overflow:hidden;background:#fff}
.qty button{width:44px;height:48px;border:none;background:#fff;font-size:18px;font-weight:800}
.qty span{min-width:36px;text-align:center;font-weight:800}
.check-row{display:flex;gap:10px;align-items:flex-start;background:var(--ivory);border:1px solid var(--line);border-radius:16px;padding:14px;margin:14px 0;font-size:14px}
.check-row input{width:20px;height:20px;margin-top:2px;accent-color:var(--red)}
.accordion{border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff;margin-top:12px}
.accordion details{border-bottom:1px solid var(--line)}
.accordion details:last-child{border-bottom:none}
.accordion summary{padding:16px 18px;font-weight:700;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;min-height:52px}
.accordion summary::-webkit-details-marker{display:none}
.accordion .body{padding:0 18px 16px;color:var(--muted);font-size:14px}
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.field{display:flex;flex-direction:column;gap:6px}
.field label{font-size:13px;font-weight:700;color:var(--pine)}
.field input,.field textarea,.field select{padding:13px 15px;border:1px solid var(--line);border-radius:14px;font-size:15px;font-family:inherit;background:#fff;min-height:48px;width:100%}
.field textarea{min-height:120px;resize:vertical}
.cart-layout{display:grid;grid-template-columns:1.4fr .8fr;gap:24px;align-items:start;padding:48px 0}
.cart-item{display:flex;gap:16px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:16px;margin-bottom:14px}
.cart-item img{width:96px;height:120px;object-fit:cover;border-radius:14px;background:var(--ivory)}
.cart-item h3{font-family:'Playfair Display',Georgia,serif;color:var(--pine)}
.cart-summary{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;position:sticky;top:90px}
.cart-summary .line{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px dashed var(--line);font-size:14px}
.cart-summary .total{font-size:20px;font-weight:800;color:var(--pine);border-bottom:none}
.empty{text-align:center;padding:64px 24px;background:#fff;border:1px dashed var(--line);border-radius:24px}
.empty .icon{width:48px;height:48px;color:var(--gold-dark);margin-bottom:12px}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .7s ease,transform .7s ease}
.reveal.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}}
/* ===== TABLET ===== */
@media(max-width:1024px){
  nav.main{gap:14px;font-size:12.5px}
  .crafted-grid{grid-template-columns:repeat(2,1fr)}
  .trust{grid-template-columns:repeat(2,1fr)}
}
/* ===== MOBILE / TABLET NAV ===== */
@media(max-width:900px){
  nav.main{display:none}
  .hamburger{display:grid}
  .header-actions .btn{display:none}
  .hero-grid,.xmas-grid,.split,.pdp,.cart-layout{grid-template-columns:1fr}
  .cats,.wear-grid,.products,.best-grid{grid-template-columns:repeat(2,1fr)}
  .gift-cards,.how-grid{grid-template-columns:1fr}
  .footer-grid{grid-template-columns:1fr 1fr}
  .news-form{flex-direction:column}
  .mobile-nav{display:block}
  body{padding-bottom:76px}
  .toast{bottom:96px}
  .cart-summary{position:static}
  .form-grid{grid-template-columns:1fr}
  .tree-deco{width:76px}
  .filter-bar{justify-content:flex-start;flex-wrap:nowrap;overflow-x:auto;padding-bottom:8px;scrollbar-width:none}
  .filter-bar::-webkit-scrollbar{display:none}
  .filter-bar button{flex:none}
}
/* ===== SMALL MOBILE ===== */
@media(max-width:560px){
  .cats,.wear-grid,.products,.best-grid,.crafted-grid,.trust{grid-template-columns:1fr}
  .products{grid-template-columns:repeat(2,1fr);gap:14px}
  .product .body{padding:14px}
  .product h3{font-size:17px}
  .add{padding:10px 12px;font-size:12px}
  .countdown div{min-width:64px;padding:10px}
  .xmas-card{padding:24px}
  .exclusive .box{padding:24px}
  .hero-ctas .btn{flex:1}
  .logo .mark{letter-spacing:.1em}
  .vs-table{font-size:13px}
}
@media(max-width:380px){.products{grid-template-columns:1fr}}
"""

JS = r"""
let cart=0;try{cart=parseInt(localStorage.getItem('sera_cart')||'0')}catch(e){}
const cartCount=document.getElementById('cartCount'),cartCountM=document.getElementById('cartCountM');
function syncCart(){if(cartCount)cartCount.textContent=cart;if(cartCountM)cartCountM.textContent=cart;try{localStorage.setItem('sera_cart',cart)}catch(e){}}
syncCart();
const toast=document.getElementById('toast'),toastText=document.getElementById('toastText');let toastTimer;
function showToast(msg){if(!toast)return;toastText.textContent=msg;toast.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>toast.classList.remove('show'),2200)}
document.addEventListener('click',e=>{
  const btn=e.target.closest('.add');if(!btn)return;
  cart++;syncCart();const name=btn.dataset.name||'Item';
  btn.classList.add('added');const old=btn.innerHTML;btn.innerHTML='<svg class="icon"><use href="#i-check"/></svg> Added';
  showToast(name+' added to your cart');
  setTimeout(()=>{btn.classList.remove('added');btn.innerHTML=old},1400);
});
const menuBtn=document.getElementById('menuBtn'),drawer=document.getElementById('drawer'),overlay=document.getElementById('drawerOverlay'),closeDrawer=document.getElementById('closeDrawer');
function toggleDrawer(open){if(drawer)drawer.classList.toggle('open',open);if(overlay)overlay.classList.toggle('show',open);document.body.style.overflow=open?'hidden':''}
if(menuBtn)menuBtn.addEventListener('click',()=>toggleDrawer(true));
if(closeDrawer)closeDrawer.addEventListener('click',()=>toggleDrawer(false));
if(overlay)overlay.addEventListener('click',()=>toggleDrawer(false));
const header=document.getElementById('siteHeader');addEventListener('scroll',()=>header&&header.classList.toggle('scrolled',scrollY>10),{passive:true});
const copyBtn=document.getElementById('copyCode');
if(copyBtn)copyBtn.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('ST50');showToast('Code ST50 copied — 50% off at checkout')}catch(e){showToast('Your code is ST50 — 50% off at checkout')}});
function tick(){const el=document.getElementById('cd-d');if(!el)return;const now=new Date();let target=new Date(now.getFullYear(),11,25);if(now>target)target.setFullYear(now.getFullYear()+1);const start=new Date(target.getFullYear(),0,1);const diff=target-now;const d=Math.floor(diff/864e5),h=Math.floor(diff/36e5)%24,m=Math.floor(diff/6e4)%60,s=Math.floor(diff/1e3)%60;el.textContent=d;document.getElementById('cd-h').textContent=String(h).padStart(2,'0');document.getElementById('cd-m').textContent=String(m).padStart(2,'0');document.getElementById('cd-s').textContent=String(s).padStart(2,'0');const bar=document.getElementById('countBar');if(bar){const pct=Math.min(100,Math.max(0,((now-start)/(target-start))*100));bar.style.width=pct.toFixed(1)+'%'}}
tick();setInterval(tick,1000);
const newsForm=document.getElementById('newsForm');
if(newsForm)newsForm.addEventListener('submit',e=>{e.preventDefault();const m=document.getElementById('newsMsg');if(m)m.textContent='Welcome to Seraphina! Your 10% Christmas code is on its way.';showToast('Subscribed — check your inbox for 10% off');newsForm.reset()});
const contactForm=document.getElementById('contactForm');
if(contactForm)contactForm.addEventListener('submit',e=>{e.preventDefault();showToast('Message sent — we will reply within 1-2 business days');contactForm.reset()});
document.querySelectorAll('.filter-bar button').forEach(btn=>{btn.addEventListener('click',()=>{document.querySelectorAll('.filter-bar button').forEach(b=>b.classList.remove('active'));btn.classList.add('active');const f=btn.dataset.filter;document.querySelectorAll('.product').forEach(card=>{const show=f==='all'||(card.dataset.tags||'').includes(f);card.classList.toggle('hidden',!show)})})});
const reduceMotion=matchMedia('(prefers-reduced-motion: reduce)').matches;
const c=document.getElementById('snow');
if(c&&!reduceMotion){const ctx=c.getContext('2d');let W,H,flakes=[];function resize(){W=c.width=c.offsetWidth;H=c.height=c.offsetHeight;const n=W<640?35:70;flakes=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.2+.6,s:Math.random()*1+.4,o:Math.random()*.6+.3,ph:Math.random()*6.28}))}resize();addEventListener('resize',resize);(function loop(){ctx.clearRect(0,0,W,H);ctx.fillStyle='#fff';flakes.forEach(f=>{ctx.globalAlpha=f.o;ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,7);ctx.fill();f.y+=f.s;f.x+=Math.sin((f.y+f.ph*30)/30)*.4;if(f.y>H){f.y=-5;f.x=Math.random()*W}});requestAnimationFrame(loop)})()}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
/* PDP qty + thumbs */
document.querySelectorAll('[data-qty]').forEach(btn=>{btn.addEventListener('click',()=>{const out=document.getElementById('qtyVal');let v=parseInt(out.textContent||'1');v=btn.dataset.qty==='+'?v+1:Math.max(1,v-1);out.textContent=v})});
document.querySelectorAll('.thumbs button').forEach(b=>{b.addEventListener('click',()=>{document.querySelectorAll('.thumbs button').forEach(x=>x.classList.remove('active'));b.classList.add('active');const main=document.getElementById('pdpMain');if(main)main.src=b.dataset.src})});
"""

SPRITE = r"""
<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
<symbol id="i-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></symbol>
<symbol id="i-bag" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l1 14H5L6 7Z"/><path d="M9 10V6a3 3 0 0 1 6 0v4"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6l7-3Z"/><path d="m9 12 2 2 4-4"/></symbol>
<symbol id="i-truck" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></symbol>
<symbol id="i-return" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></symbol>
<symbol id="i-gift" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="4"/><path d="M5 12v9h14v-9M12 8v13M12 8s-4 0-5.5-1.5A2.5 2.5 0 0 1 12 4c1 1.5 0 4 0 4Zm0 0s4 0 5.5-1.5A2.5 2.5 0 0 0 12 4c-1 1.5 0 4 0 4Z"/></symbol>
<symbol id="i-tree" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 7 10h3l-4 5h12l-4-5h3L12 3Z"/><path d="M12 15v4M9 21h6"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4 6.1 20.5l1.2-6.5L2.5 9.4l6.6-.9L12 2.5Z"/></symbol>
<symbol id="i-snow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v20M4 6l16 12M20 6 4 18M12 2l-2 3m2-3 2 3M12 22l-2-3m2 3 2-3M4 6l3.5.5M4 6 4.5 9.5M20 18l-3.5-.5m3.5.5-.5-3.5M20 6l-3.5.5M20 6l-.5 3.5M4 18l3.5-.5M4 18l.5-3.5"/></symbol>
<symbol id="i-bell" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 9a6 6 0 1 0-12 0c0 6-2 7-2 7h16s-2-1-2-7"/><path d="M10 20a2 2 0 0 0 4 0"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3.4 1-4.5 2.5C10.9 4 9.3 3 7.5 3A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7 7-7Z"/></symbol>
<symbol id="i-sparkle" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3Z"/><path d="M19 15l.9 2.6L22.5 18.5l-2.6.9L19 22l-.9-2.6-2.6-.9 2.6-.9L19 15Z"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-layers" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/></symbol>
<symbol id="i-gem" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12l3 5-9 13L3 8l3-5Z"/><path d="M3 8h18M12 21 8 8l2-5h4l2 5-4 13"/></symbol>
<symbol id="i-badge" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><path d="m9 9 2 2 4-4M8.5 14 7 22l5-3 5 3-1.5-8"/></symbol>
<symbol id="i-copy" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
<symbol id="i-package" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8 12 3 3 8v8l9 5 9-5V8Z"/><path d="m3 8 9 5 9-5M12 13v8"/></symbol>
<symbol id="i-pen" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3a2.8 2.8 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3Z"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 11 9-8 9 8"/><path d="M5 10v10h14V10"/></symbol>
<symbol id="i-tiktok" viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3c.4 2.2 1.8 3.6 4 3.9v3c-1.6 0-3-.5-4-1.3v6.6c0 3.5-2.5 5.8-5.7 5.8A5.4 5.4 0 0 1 5.4 15c0-3.2 2.6-5.6 6-5.4v3.1c-1.6-.3-3 .8-3 2.3 0 1.3 1 2.3 2.3 2.3 1.5 0 2.7-1.1 2.7-2.9V3h3.2Z"/></symbol>
<symbol id="i-insta" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></symbol>
</svg>
"""

def header(active="home"):
    def cls(k): return "active" if k==active else ""
    def hot(k): return "hot" if k=="christmas" else ""
    tree = '<svg class="icon"><use href="#i-tree"/></svg>' if active=="christmas" else '<svg class="icon"><use href="#i-tree"/></svg>'
    return f"""
<div class="announce" aria-label="Promotion"><div class="announce-track">
<span><svg class="icon"><use href="#i-snow"/></svg> Limited Time Offer — Get 50% OFF — Code <b>ST50</b> — Special Promotion — Shop &amp; Save Today <svg class="icon"><use href="#i-snow"/></svg></span>
<span><svg class="icon"><use href="#i-snow"/></svg> Limited Time Offer — Get 50% OFF — Code <b>ST50</b> — Special Promotion — Shop &amp; Save Today <svg class="icon"><use href="#i-snow"/></svg></span>
<span><svg class="icon"><use href="#i-snow"/></svg> Limited Time Offer — Get 50% OFF — Code <b>ST50</b> — Special Promotion — Shop &amp; Save Today <svg class="icon"><use href="#i-snow"/></svg></span>
<span><svg class="icon"><use href="#i-snow"/></svg> Limited Time Offer — Get 50% OFF — Code <b>ST50</b> — Special Promotion — Shop &amp; Save Today <svg class="icon"><use href="#i-snow"/></svg></span>
</div></div>
<header id="siteHeader"><div class="wrap header-inner">
<button class="icon-btn hamburger" id="menuBtn" aria-label="Open menu"><svg class="icon"><use href="#i-menu"/></svg></button>
<a class="logo" href="index.html"><span class="mark">SERAPHINA<em>.</em></span><small>TREASURES</small></a>
<nav class="main" aria-label="Main navigation">
<a href="index.html" class="{cls('home')}">Home</a>
<a href="shop.html" class="{cls('shop')}">The Mother's Edit</a>
<a href="shop.html" class="{cls('shop')}">Earrings</a>
<a href="shop.html" class="{cls('shop')}">Rings</a>
<a href="shop.html" class="{cls('shop')}">Necklaces</a>
<a href="shop.html" class="{cls('shop')}">Bracelets</a>
<a href="shop.html" class="{cls('shop')}">Timepieces</a>
<a href="shop.html" class="{cls('shop')}">Hair Clips</a>
<a href="about.html" class="{cls('about')}">Our Story</a>
<a href="faq.html" class="{cls('faq')}">FAQ</a>
<a href="christmas.html" class="{cls('christmas')} hot">{tree} Christmas Edit</a>
</nav>
<div class="header-actions">
<a class="icon-btn" href="contact.html" aria-label="Contact"><svg class="icon"><use href="#i-mail"/></svg></a>
<a class="icon-btn" href="shop.html" aria-label="Search"><svg class="icon"><use href="#i-search"/></svg></a>
<a class="icon-btn" href="cart.html" aria-label="Cart"><svg class="icon"><use href="#i-bag"/></svg><span class="count" id="cartCount">0</span></a>
<a class="btn btn-dark" href="shop.html" style="padding:10px 18px;min-height:44px">Shop Now</a>
</div></div></header>
<div class="drawer-overlay" id="drawerOverlay"></div>
<aside class="drawer" id="drawer" aria-label="Mobile menu">
<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px"><strong class="serif" style="color:var(--pine);font-size:20px">Menu</strong><button class="icon-btn" id="closeDrawer" aria-label="Close menu"><svg class="icon"><use href="#i-x"/></svg></button></div>
<a href="index.html"><svg class="icon"><use href="#i-home"/></svg> Home</a>
<a href="shop.html"><svg class="icon"><use href="#i-gem"/></svg> Shop All Treasures</a>
<a href="christmas.html" class="hot"><svg class="icon"><use href="#i-tree"/></svg> Christmas Edit</a>
<a href="product.html"><svg class="icon"><use href="#i-sparkle"/></svg> Signature Piece</a>
<a href="about.html"><svg class="icon"><use href="#i-heart"/></svg> Our Story</a>
<a href="faq.html"><svg class="icon"><use href="#i-shield"/></svg> FAQ &amp; Track Order</a>
<a href="contact.html"><svg class="icon"><use href="#i-mail"/></svg> Contact</a>
<a href="cart.html"><svg class="icon"><use href="#i-bag"/></svg> Cart</a>
</aside>
"""

def footer():
    return """
<footer><div class="wrap"><div class="footer-grid">
<div><div class="logo" style="text-align:left"><span class="mark" style="color:#fff">SERAPHINA<em>.</em></span><small style="color:var(--gold2)">TREASURES</small></div><p style="font-size:14px;margin-top:14px;max-width:320px">Treasures as Fierce as Your Glow. Crafted to perfection, made to be treasured — especially at Christmas.</p></div>
<div><h4><svg class="icon"><use href="#i-gem"/></svg> Shop</h4><a href="shop.html">Earrings</a><a href="shop.html">Rings</a><a href="shop.html">Necklaces</a><a href="shop.html">Bracelets</a><a href="shop.html">All Treasures</a></div>
<div><h4><svg class="icon"><use href="#i-shield"/></svg> Help</h4><a href="faq.html">FAQ</a><a href="faq.html">Track Order</a><a href="contact.html">Contact</a><a href="about.html">Our Story</a></div>
<div><h4><svg class="icon"><use href="#i-tree"/></svg> Christmas</h4><a href="christmas.html">The Christmas Edit</a><a href="shop.html">Best Sellers</a><a href="shop.html">Gift Picks Under $70</a><a href="shop.html">The Mother's Edit</a></div>
</div><div class="footer-bottom"><span><svg class="icon"><use href="#i-snow"/></svg> © 2026 Seraphina Treasures. All rights reserved.</span><span><svg class="icon"><use href="#i-gift"/></svg> Christmas Template v3 — Code ST50 for 50% off</span></div></div></footer>
<nav class="mobile-nav" aria-label="Mobile navigation"><div class="row">
<a href="index.html"><svg class="icon"><use href="#i-home"/></svg>Home</a>
<a href="shop.html"><svg class="icon"><use href="#i-gem"/></svg>Shop</a>
<a href="christmas.html"><svg class="icon"><use href="#i-tree"/></svg>Christmas</a>
<a href="cart.html"><svg class="icon"><use href="#i-bag"/></svg>Cart<span class="count" id="cartCountM">0</span></a>
</div></nav>
<div class="toast" id="toast" role="status"><svg class="icon"><use href="#i-check"/></svg><span id="toastText">Added to cart</span></div>
"""

def page(title, active, body, desc="Seraphina Treasures Christmas 2026 — Treasures as Fierce as Your Glow"):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Seraphina Treasures — Christmas 2026</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{SPRITE}
{header(active)}
{body}
{footer()}
<script>{JS}</script>
</body></html>
"""

# ---------- Shared snippets ----------
PRODUCTS = [
 ("Arelanthe","$73.00",73,"Necklace","https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-floral-necklace_74dde68c-ccc3-4a65-bdbd-a9e3575a12a4_600x800_crop_center.jpg?v=1775877814","Christmas Pick","christmas giftready"),
 ("Aetherion","$72.00",72,"Necklace","https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-sun-moon-necklace_ad42f9aa-a8e0-45e5-a1d8-634ff6303314_600x800_crop_center.jpg?v=1776327051","","christmas"),
 ("Aegirion","$65.00",65,"Ring","https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-aegirion-gold-sun-ring_e9cfd5ee-9191-4113-89bf-af2045598c87_600x800_crop_center.jpg?v=1776334650","Under $70","under70 christmas"),
 ("Aegle","$73.00",73,"Necklace","https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-sun-opal-necklace_600x800_crop_center.jpg?v=1775913610","","christmas"),
 ("Acantha","$67.00",67,"Bracelet","https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-tiger-eye-bracelet-floral-charm_cb79c306-e753-4c93-871e-fb6c568cf0b8_600x800_crop_center.jpg?v=1778404840","Stocking Stuffer","under70 giftready"),
 ("Amunet","$59.00",59,"Necklace","https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-heart-pendant-necklace_600x800_crop_center.jpg?v=1775911751","Gift Ready","under70 giftready christmas"),
]
def product_cards():
    out=""
    for name,price,num,cat,img,badge,tags in PRODUCTS:
        bicon = "#i-tree" if "Christmas" in badge else ("#i-gift" if "Gift" in badge else "#i-snow")
        bhtml = f'<span class="badge {"gold" if "Christmas" in badge else ""}"><svg class="icon"><use href="{bicon}"/></svg> {badge}</span>' if badge else ""
        out+=f'<article class="product reveal in" data-tags="{tags}"><a class="thumb" href="product.html"><img src="{img}" alt="{name}" loading="lazy" decoding="async">{bhtml}</a><div class="body"><h3>{name}</h3><p class="meta"><svg class="icon"><use href="#i-gem"/></svg> {cat} • Signature Piece</p><div class="row"><span class="price">{price}</span><button class="add" data-name="{name}"><svg class="icon"><use href="#i-bag"/></svg> Add to Cart</button></div></div></article>'
    return out

def trust():
    return """<div class="wrap trust reveal">
<div><div class="ic"><svg class="icon"><use href="#i-badge"/></svg></div><h4>Certified</h4><p>Every piece comes with a certificate of authenticity</p></div>
<div><div class="ic"><svg class="icon"><use href="#i-shield"/></svg></div><h4>Secure</h4><p>Safe and trusted shopping since day one</p></div>
<div><div class="ic"><svg class="icon"><use href="#i-truck"/></svg></div><h4>Fast Shipping</h4><p>5–14 business days fast shipping delivery.</p></div>
<div><div class="ic"><svg class="icon"><use href="#i-return"/></svg></div><h4>Easy Returns</h4><p>A £8 fee applies to all approved returns for processing costs.</p></div></div>"""

def newsletter():
    return """<section class="wrap" style="padding-bottom:8px"><div class="newsletter reveal">
<div class="news-ic"><svg class="icon"><use href="#i-gift"/></svg></div>
<p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-mail"/></svg> Join Seraphina</p>
<h2>Be the first to access new collections, exclusive offers, and limited pieces.</h2>
<p>Plus get 10% off your first Christmas order when you join today.</p>
<form class="news-form" id="newsForm"><input type="email" required placeholder="Your email address" aria-label="Email address"><button type="submit"><svg class="icon"><use href="#i-mail"/></svg> Submit</button></form>
<p class="news-msg" id="newsMsg" role="status"></p></div></section>"""

def crafted():
    return """<section class="wrap" style="padding:56px 0"><div class="section-head reveal"><p class="eyebrow"><svg class="icon"><use href="#i-gem"/></svg> Our Craft</p><h2>Crafted to Perfection</h2><div class="ornament"><svg class="icon"><use href="#i-sparkle"/></svg></div><p>A commitment to precision defines every creation. Through refined craftsmanship and meticulous attention to detail, each piece is perfected to embody elegance, durability, and timeless sophistication.</p></div>
<div class="crafted-grid">
<div class="craft reveal"><div class="craft-ic"><svg class="icon"><use href="#i-layers"/></svg></div><h3>Advanced PVD Coating</h3><p>We use premium Physical Vapor Deposition (PVD) technology to create a dense, long-lasting finish — resistant to tarnish, fading, and everyday wear.</p><a href="about.html">See more <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="craft reveal"><div class="craft-ic"><svg class="icon"><use href="#i-gem"/></svg></div><h3>Meticulous Detail Setting</h3><p>Our skilled artisans carefully place and adjust every stone and component with precision for balance, symmetry, and exceptional craftsmanship.</p><a href="about.html">See more <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="craft reveal"><div class="craft-ic"><svg class="icon"><use href="#i-sparkle"/></svg></div><h3>Four-Stage Precision Polishing</h3><p>Every piece undergoes a minimum of four polishing stages to achieve a flawless, mirror-like shine and a refined, luxury finish.</p><a href="about.html">See more <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="craft reveal"><div class="craft-ic"><svg class="icon"><use href="#i-badge"/></svg></div><h3>Rigorous Quality Inspection</h3><p>Before it reaches you, every piece is thoroughly inspected to meet our highest standards of quality, durability, and finish.</p><a href="about.html">See more <svg class="icon"><use href="#i-arrow"/></svg></a></div>
</div></section>"""

# ---------- INDEX ----------
index_body = f"""
<section class="hero">
<div class="garland-wrap" aria-hidden="true"><svg class="garland-wire" viewBox="0 0 1200 22" preserveAspectRatio="none"><path d="M0 4 Q 300 22 600 8 T 1200 6" fill="none" stroke="rgba(232,207,160,.5)" stroke-width="1.5"/></svg><div class="garland"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
<canvas id="snow"></canvas>
<div class="wrap hero-grid"><div>
<p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-sparkle"/></svg> Christmas 2026 <svg class="icon"><use href="#i-sparkle"/></svg></p>
<h1>Seraphina <em>Treasures</em></h1><p class="tagline">Treasures as Fierce as Your Glow</p>
<p class="lead"><strong style="color:#fff">2026 Seraphina Collection.</strong> Step into refined elegance with the 2026 Seraphina Collection — where every piece is crafted to perfection, designed to elevate your everyday style with timeless beauty and modern sophistication.</p>
<div class="hero-ctas"><a class="btn btn-gold" href="christmas.html"><svg class="icon"><use href="#i-gift"/></svg> Shop the Christmas Edit</a><a class="btn btn-outline" href="shop.html">Explore 2026 Collection <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="hero-badges"><span><svg class="icon"><use href="#i-gift"/></svg> Free Gift Wrapping</span><span><svg class="icon"><use href="#i-snow"/></svg> Code ST50 — 50% Off</span><span><svg class="icon"><use href="#i-badge"/></svg> Certified Authentic</span></div>
</div><div class="hero-img">
<svg class="tree-deco" viewBox="0 0 100 120" aria-hidden="true"><g fill="none" stroke="#e8cfa0" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M50 8 30 38h10L24 62h52L60 38h10L50 8Z" fill="#1b4d34"/><path d="M50 62v14M38 82h24M50 76v6" stroke="#c9a86a"/><circle cx="50" cy="30" r="3" fill="#e8cfa0" stroke="none"/><circle cx="42" cy="48" r="2.5" fill="#b4233a" stroke="none"/><circle cx="58" cy="48" r="2.5" fill="#ffd166" stroke="none"/><path d="M50 2l1.5 3.5L55 7l-3.5 1.5L50 12l-1.5-3.5L45 7l3.5-1.5L50 2Z" fill="#e8cfa0" stroke="none"/></g></svg>
<div class="frame"><img src="https://seraphinatreasures.com/cdn/shop/files/Portrait_of_a_red-haired_woman_wearing_layered_gol_ac220229-bb3b-4b63-a9f6-482c33da0603.png?v=1775974125&width=2400" alt="Seraphina Treasures — 2026 Collection" fetchpriority="high"></div>
<div class="ribbon"><div><b><svg class="icon"><use href="#i-gift"/></svg> The Christmas Edit</b><small>Gift-ready treasures, wrapped with love</small></div><span class="price-tag">From $59</span></div>
</div></div></section>

<section class="wrap cats reveal" aria-label="Shop by category">
<a class="cat" href="shop.html"><div class="circle"><img src="https://seraphinatreasures.com/cdn/shop/files/Woman_wearing_layered_crimson_and_gold_necklaces_p.png?v=1775695946&width=400" alt="Necklaces" loading="lazy" decoding="async"></div><h3>Necklaces</h3><p>Layered &amp; statement pieces</p></a>
<a class="cat" href="shop.html"><div class="circle"><img src="https://seraphinatreasures.com/cdn/shop/files/Profile_portrait_of_a_woman_wearing_sculptural_red.png?v=1775695965&width=400" alt="Earrings" loading="lazy" decoding="async"></div><h3>Earrings</h3><p>Sculptural &amp; elegant</p></a>
<a class="cat" href="shop.html"><div class="circle"><img src="https://seraphinatreasures.com/cdn/shop/files/Model_wearing_ornate_gold_and_gemstone_rings_hands.png?v=1775695952&width=400" alt="Rings" loading="lazy" decoding="async"></div><h3>Rings</h3><p>Ornate gold &amp; gemstone</p></a>
</section>

<section class="xmas" id="christmas"><div class="wrap"><div class="xmas-card reveal"><div class="xmas-grid"><div>
<p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-tree"/></svg> New — Holiday Collection</p>
<h2>The <em>Christmas</em> Edit<br>Gifts That Glow</h2>
<p class="lead">Curated treasures for her, for Mom, and for the one who has everything. Every Christmas order arrives gift-wrapped with our signature keepsake necklace included.</p>
<div class="countdown" aria-label="Countdown to Christmas"><div><b id="cd-d">--</b><small>Days</small></div><div><b id="cd-h">--</b><small>Hours</small></div><div><b id="cd-m">--</b><small>Mins</small></div><div><b id="cd-s">--</b><small>Secs</small></div></div>
<div class="count-progress" aria-hidden="true"><i id="countBar" style="width:40%"></i></div>
<div class="code-row"><span>Until Christmas Day — order early for guaranteed holiday delivery.</span></div>
<div class="code-row" style="margin-top:10px"><span class="code-pill">CODE: ST50 — 50% OFF <button type="button" id="copyCode"><svg class="icon"><use href="#i-copy"/></svg> Copy</button></span></div>
<div class="xmas-perks"><span><svg class="icon"><use href="#i-gift"/></svg> Free gift wrapping</span><span><svg class="icon"><use href="#i-heart"/></svg> Free exclusive necklace</span><span><svg class="icon"><use href="#i-pen"/></svg> Handwritten note</span></div>
<div style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn btn-gold" href="shop.html"><svg class="icon"><use href="#i-gift"/></svg> Shop Gift Picks</a><a class="btn btn-outline" href="shop.html">All Treasures <svg class="icon"><use href="#i-arrow"/></svg></a></div>
</div><div class="gift-cards">
<div class="gift"><div class="gift-ic"><svg class="icon"><use href="#i-snow"/></svg></div><p class="eyebrow">Under $70</p><h4>Stocking Stuffers</h4><p>Amunet, Acantha &amp; more — small treasures, big glow.</p><a class="gift-link" href="shop.html">Shop now <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="gift"><div class="gift-ic"><svg class="icon"><use href="#i-heart"/></svg></div><p class="eyebrow">For Mom</p><h4>The Mother's Edit</h4><p>Timeless pieces she'll wear every day — and treasure forever.</p><a class="gift-link" href="shop.html">Shop now <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="gift"><div class="gift-ic"><svg class="icon"><use href="#i-star"/></svg></div><p class="eyebrow">Best Sellers</p><h4>Most Gifted</h4><p>Neith, Zephoria &amp; Asterienne — loved, worn, gifted with love.</p><a class="gift-link" href="shop.html">Shop now <svg class="icon"><use href="#i-arrow"/></svg></a></div>
</div></div></div>
<div class="how-grid">
<div class="how reveal"><div class="step-ic"><svg class="icon"><use href="#i-gift"/></svg></div><div><span class="step-no">Step 01</span><h4>Pick a treasure</h4><p>Choose from the Christmas Edit — every piece is gift-ready.</p></div></div>
<div class="how reveal"><div class="step-ic"><svg class="icon"><use href="#i-package"/></svg></div><div><span class="step-no">Step 02</span><h4>We wrap it with love</h4><p>Free signature wrapping + exclusive keepsake necklace in every box.</p></div></div>
<div class="how reveal"><div class="step-ic"><svg class="icon"><use href="#i-truck"/></svg></div><div><span class="step-no">Step 03</span><h4>Delivered by Christmas</h4><p>Order by Dec 18 for guaranteed holiday delivery (5–14 business days).</p></div></div>
</div>
<div class="delivery-strip reveal"><svg class="icon icon-lg"><use href="#i-bell"/></svg><div><b>Christmas delivery cutoff: Dec 18</b><p>Order before Dec 18 to arrive by Christmas Day. Code ST50 applied at checkout.</p></div><span class="spacer"></span><a class="btn btn-gold" href="shop.html"><svg class="icon"><use href="#i-clock"/></svg> Order Now</a></div>
</div></section>

<section class="exclusive"><div class="wrap"><div class="box reveal">
<span class="gift-badge"><svg class="icon icon-sm"><use href="#i-gift"/></svg> Included With Every Package</span>
<h2 class="serif" style="font-size:clamp(28px,4vw,40px);color:var(--pine);margin-top:14px">The Seraphina Exclusive Necklace</h2>
<div class="ornament"><svg class="icon"><use href="#i-sparkle"/></svg></div>
<img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-cameo-necklace.jpg?v=1775895140&width=1800" alt="Seraphina Gold Cameo Necklace" loading="lazy" decoding="async">
<p style="color:var(--muted);margin-top:18px">A signature keepsake, included with every package and reserved exclusively for you.</p>
<p style="color:var(--muted)">Featuring the Seraphina signature emblem and a hidden engraving on the reverse:</p>
<blockquote>"The real treasure is you."<br><small style="font-size:16px;color:var(--muted)">Because the most precious treasure was never the jewelry — it has <em>always</em> been <em>you</em>.</small></blockquote>
<a class="btn btn-dark" href="shop.html"><svg class="icon"><use href="#i-gift"/></svg> Shop Now</a>
</div></div></section>

<section class="section wrap"><div class="section-head reveal"><p class="eyebrow"><svg class="icon"><use href="#i-sparkle"/></svg> Shop by Category</p><h2>Wear What Moves You.</h2><div class="ornament"><svg class="icon"><use href="#i-star"/></svg></div></div>
<div class="wear-grid">
<div class="wear-card reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/9c3b5db3-73ca-4512-bfe5-3678be6584f9.jpg?v=1776071133&width=1400" alt="Rings" loading="lazy" decoding="async"><div class="overlay"><h3>Sealed in Sophistication</h3><a href="shop.html">Shop Rings <svg class="icon"><use href="#i-arrow"/></svg></a></div></div>
<div class="wear-card reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/84930cda-fdde-4ab0-81d7-adc1c1a829bc.jpg?v=1776071302&width=1400" alt="Earrings" loading="lazy" decoding="async"><div class="overlay"><h3>Echoes of Elegance</h3><a href="shop.html">Shop Earrings <svg class="icon"><use href="#i-arrow"/></svg></a></div></div>
<div class="wear-card reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/83958a46-2729-4656-9aba-4aea88ba42ac.jpg?v=1776071378&width=1400" alt="Timepieces" loading="lazy" decoding="async"><div class="overlay"><h3>Make Time Matter</h3><a href="shop.html">Shop Timepieces <svg class="icon"><use href="#i-arrow"/></svg></a></div></div>
<div class="wear-card reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/2d32e481-522e-47e4-bc7a-3301b825f5f3.jpg?v=1776071352&width=1400" alt="Bracelets" loading="lazy" decoding="async"><div class="overlay"><h3>Grace at Hand</h3><a href="shop.html">Shop Bracelets <svg class="icon"><use href="#i-arrow"/></svg></a></div></div>
<div class="wear-card reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/9f34831d-eea5-40d7-8451-f382b4a09a41.jpg?v=1776071378&width=1400" alt="Necklaces" loading="lazy" decoding="async"><div class="overlay"><h3>The Focal Point</h3><a href="shop.html">Shop Necklaces <svg class="icon"><use href="#i-arrow"/></svg></a></div></div>
<div class="wear-card reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/7f59db9f-3ef9-491b-ae92-4e5b75359b80.jpg?v=1776071405&width=1400" alt="Hair Clips" loading="lazy" decoding="async"><div class="overlay"><h3>Refined Hold</h3><a href="shop.html">Shop Hairclips <svg class="icon"><use href="#i-arrow"/></svg></a></div></div>
</div></section>

<section class="section wrap" style="padding-top:10px"><div class="section-head reveal"><p class="eyebrow"><svg class="icon"><use href="#i-gift"/></svg> Signature Piece — ₱2,500</p><h2>Discover Your Signature Piece.</h2><div class="ornament"><svg class="icon"><use href="#i-sparkle"/></svg></div><p>Each piece is crafted to reflect your style, presence, and personality — wear what moves you.</p></div>
<div class="filter-bar reveal"><button class="active" data-filter="all"><svg class="icon"><use href="#i-sparkle"/></svg> All Gifts</button><button data-filter="under70"><svg class="icon"><use href="#i-snow"/></svg> Under $70</button><button data-filter="christmas"><svg class="icon"><use href="#i-tree"/></svg> Christmas Picks</button><button data-filter="giftready"><svg class="icon"><use href="#i-gift"/></svg> Gift Ready</button></div>
<div class="products">{product_cards()}</div>
<div style="text-align:center;margin-top:28px"><a class="btn btn-dark" href="shop.html">View All Treasures <svg class="icon"><use href="#i-arrow"/></svg></a></div>
</section>

<section class="best"><div class="wrap"><div class="section-head reveal"><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-star"/></svg> Best Sellers</p><h2>Loved. Worn. Gifted.</h2><p>Our most-loved treasures — perfect for Christmas gifting.</p></div>
<div class="best-grid">
<div class="best-card reveal"><div class="thumb"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-heart-zircon-necklace.jpg?v=1775912736&width=900" alt="Neith" loading="lazy" decoding="async"></div><div class="body"><div><h3><svg class="icon"><use href="#i-star"/></svg> Neith</h3><small>Heart-shaped crystal zircon pendant</small></div><a class="btn btn-gold" style="padding:10px 16px;min-height:44px" href="product.html">Shop</a></div></div>
<div class="best-card reveal"><div class="thumb"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-zephoria-layered-necklace-gold-silver-mixed-metal.jpg?v=1775823782&width=900" alt="Zephoria" loading="lazy" decoding="async"></div><div class="body"><div><h3><svg class="icon"><use href="#i-star"/></svg> Zephoria</h3><small>Multilayer mixed-color chains</small></div><a class="btn btn-gold" style="padding:10px 16px;min-height:44px" href="product.html">Shop</a></div></div>
<div class="best-card reveal"><div class="thumb"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-leaf-zircon-earrings.jpg?v=1775891119&width=900" alt="Asterienne" loading="lazy" decoding="async"></div><div class="body"><div><h3><svg class="icon"><use href="#i-star"/></svg> Asterienne</h3><small>Leaf drop zircon earrings</small></div><a class="btn btn-gold" style="padding:10px 16px;min-height:44px" href="product.html">Shop</a></div></div>
</div></div></section>
{trust()}
<section class="wrap split" style="padding-bottom:56px">
<div class="panel dark reveal"><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-heart"/></svg> Follow Us on Social Media</p><h2>Stay connected for daily updates, new arrivals, and styling inspiration.</h2><p>Join our community for Christmas styling tips, early access to drops, and behind-the-scenes craftsmanship.</p><div class="social-btns"><a href="https://www.tiktok.com/@seraphinatreasures" target="_blank" rel="noopener"><svg class="icon"><use href="#i-tiktok"/></svg> TikTok</a><a href="https://www.instagram.com/theseraphina.co" target="_blank" rel="noopener"><svg class="icon"><use href="#i-insta"/></svg> Instagram</a></div><p style="margin-top:18px;font-size:13px;position:relative;z-index:2">Holiday tip: tag <strong>@theseraphina.co</strong> with your Christmas glow for a chance to be featured.</p></div>
<div class="panel reveal"><p class="eyebrow"><svg class="icon"><use href="#i-shield"/></svg> Why Choose Us</p><h2>Why choose Seraphina Treasures?</h2><table class="vs-table"><tr><th>Seraphina Treasures <span class="vs-badge">Us</span></th><th>Other Brands <span class="vs-badge red">Them</span></th></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> High quality materials</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Inferior Materials</td></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> Reinforced corrosion resistance, environmentally friendly and recyclable</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Easy to break, unsustainable</td></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> Precision Craftsmanship — Thick plated layer for scratch resistance</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Poor Quality — Easy to fade, poor adhesion</td></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> Safe for Skin — Surface light without nickel release, certificate authentication</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Harmful Metals — Contains irritating metals, sensitizing</td></tr></table></div>
</section>
{crafted()}
{newsletter()}
"""

# ---------- SHOP ----------
shop_body = f"""
<section class="page-hero"><div class="wrap"><nav class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Shop</span></nav><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-gem"/></svg> All Treasures</p><h1>Shop <em>Seraphina</em></h1><p>2026 Seraphina Collection — Treasures as Fierce as Your Glow. Every piece crafted to perfection.</p></div></section>
<section class="section wrap"><div class="section-head reveal"><p class="eyebrow"><svg class="icon"><use href="#i-gift"/></svg> Gift Finder</p><h2>Find Her Perfect Gift</h2><div class="ornament"><svg class="icon"><use href="#i-sparkle"/></svg></div><p>Filter by budget or occasion — all orders include free gift wrapping &amp; the exclusive keepsake necklace.</p></div>
<div class="filter-bar reveal"><button class="active" data-filter="all"><svg class="icon"><use href="#i-sparkle"/></svg> All</button><button data-filter="under70"><svg class="icon"><use href="#i-snow"/></svg> Under $70</button><button data-filter="christmas"><svg class="icon"><use href="#i-tree"/></svg> Christmas Picks</button><button data-filter="giftready"><svg class="icon"><use href="#i-gift"/></svg> Gift Ready</button></div>
<div class="products">{product_cards()}</div></section>
<section class="best"><div class="wrap"><div class="section-head reveal"><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-star"/></svg> Best Sellers</p><h2>Most Gifted This Christmas</h2><p>Neith, Zephoria &amp; Asterienne — loved, worn, gifted with love.</p></div><div class="best-grid">
<div class="best-card reveal"><div class="thumb"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-heart-zircon-necklace.jpg?v=1775912736&width=900" alt="Neith" loading="lazy" decoding="async"></div><div class="body"><div><h3><svg class="icon"><use href="#i-star"/></svg> Neith</h3><small>Heart-shaped crystal zircon pendant</small></div><a class="btn btn-gold" style="padding:10px 16px;min-height:44px" href="product.html">Shop</a></div></div>
<div class="best-card reveal"><div class="thumb"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-zephoria-layered-necklace-gold-silver-mixed-metal.jpg?v=1775823782&width=900" alt="Zephoria" loading="lazy" decoding="async"></div><div class="body"><div><h3><svg class="icon"><use href="#i-star"/></svg> Zephoria</h3><small>Multilayer mixed-color chains</small></div><a class="btn btn-gold" style="padding:10px 16px;min-height:44px" href="product.html">Shop</a></div></div>
<div class="best-card reveal"><div class="thumb"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-leaf-zircon-earrings.jpg?v=1775891119&width=900" alt="Asterienne" loading="lazy" decoding="async"></div><div class="body"><div><h3><svg class="icon"><use href="#i-star"/></svg> Asterienne</h3><small>Leaf drop zircon earrings</small></div><a class="btn btn-gold" style="padding:10px 16px;min-height:44px" href="product.html">Shop</a></div></div>
</div></div></section>
{trust()}{newsletter()}
"""

# ---------- PRODUCT ----------
product_body = f"""
<section class="wrap"><nav class="breadcrumb" style="justify-content:flex-start;padding-top:24px;color:var(--muted)"><a href="index.html" style="color:var(--red)">Home</a> <span>/</span> <a href="shop.html" style="color:var(--red)">Shop</a> <span>/</span> <span>Arelanthe</span></nav>
<div class="pdp"><div class="pdp-gallery reveal">
<div class="main-img"><img id="pdpMain" src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-floral-necklace_74dde68c-ccc3-4a65-bdbd-a9e3575a12a4_600x800_crop_center.jpg?v=1775877814" alt="Arelanthe necklace" fetchpriority="high"></div>
<div class="thumbs"><button class="active" data-src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-floral-necklace_74dde68c-ccc3-4a65-bdbd-a9e3575a12a4_600x800_crop_center.jpg?v=1775877814" aria-label="View 1"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-floral-necklace_74dde68c-ccc3-4a65-bdbd-a9e3575a12a4_600x800_crop_center.jpg?v=1775877814" alt="" loading="lazy"></button><button data-src="https://seraphinatreasures.com/cdn/shop/files/Woman_wearing_layered_crimson_and_gold_necklaces_p.png?v=1775695946&width=800" aria-label="View 2"><img src="https://seraphinatreasures.com/cdn/shop/files/Woman_wearing_layered_crimson_and_gold_necklaces_p.png?v=1775695946&width=400" alt="" loading="lazy"></button><button data-src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-cameo-necklace.jpg?v=1775895140&width=800" aria-label="View 3"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-cameo-necklace.jpg?v=1775895140&width=400" alt="" loading="lazy"></button></div>
</div><div class="pdp-info reveal">
<p class="eyebrow"><svg class="icon"><use href="#i-tree"/></svg> Christmas Pick • Signature Piece</p>
<h1>Arelanthe</h1>
<p style="color:var(--muted);margin-top:8px">Lovely flower pendant necklace — gold floral design, crafted to perfection.</p>
<p class="pdp-price">$73.00 <s>$146.00</s> <span style="font-size:13px;background:#fdf0f2;color:var(--red);padding:5px 10px;border-radius:999px;vertical-align:middle">ST50 — 50% OFF</span></p>
<div style="display:flex;gap:8px;flex-wrap:wrap"><span style="display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:700;background:var(--ivory);border:1px solid var(--line);padding:8px 12px;border-radius:999px"><svg class="icon icon-sm"><use href="#i-badge"/></svg> Certified Authentic</span><span style="display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:700;background:var(--ivory);border:1px solid var(--line);padding:8px 12px;border-radius:999px"><svg class="icon icon-sm"><use href="#i-gift"/></svg> Gift Ready</span></div>
<div class="qty-row"><div class="qty"><button data-qty="-" aria-label="Decrease quantity">−</button><span id="qtyVal">1</span><button data-qty="+" aria-label="Increase quantity">+</button></div><button class="add" data-name="Arelanthe" style="flex:1;justify-content:center;padding:14px"><svg class="icon"><use href="#i-bag"/></svg> Add to Cart</button></div>
<a class="btn btn-gold btn-block" href="cart.html"><svg class="icon"><use href="#i-gift"/></svg> Buy It Now — Gift Wrapped</a>
<label class="check-row"><input type="checkbox" checked><span><strong>Free Christmas gift wrapping</strong> + handwritten note + exclusive keepsake necklace included in every package.</span></label>
<div class="accordion">
<details open><summary>Details &amp; Materials <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">High quality materials with reinforced corrosion resistance. Advanced PVD coating for a dense, long-lasting finish. Safe for skin — no nickel release, certificate authentication included.</div></details>
<details><summary>Shipping &amp; Christmas Delivery <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">5–14 business days fast shipping. Order by Dec 18 for guaranteed Christmas delivery. Use code ST50 for 50% off at checkout.</div></details>
<details><summary>Returns <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">Easy returns — a £8 fee applies to all approved returns for processing costs. See FAQ for details.</div></details>
</div>
</div></div></section>
<section class="section wrap" style="padding-top:10px"><div class="section-head reveal"><p class="eyebrow"><svg class="icon"><use href="#i-sparkle"/></svg> You May Also Love</p><h2>Complete Her Christmas Glow</h2><div class="ornament"><svg class="icon"><use href="#i-star"/></svg></div></div><div class="products">{product_cards()}</div></section>
{trust()}
"""

# ---------- CHRISTMAS ----------
christmas_body = f"""
<section class="page-hero"><div class="wrap"><nav class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Christmas Edit</span></nav><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-tree"/></svg> Holiday Collection 2026</p><h1>The <em>Christmas</em> Edit</h1><p>Gifts That Glow — curated treasures for her, for Mom, and for the one who has everything.</p></div></section>
<section class="xmas" style="padding-top:48px"><div class="wrap"><div class="xmas-card reveal"><div class="xmas-grid"><div>
<p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-bell"/></svg> Limited Time — 50% Off</p>
<h2>Order by <em>Dec 18</em><br>for Christmas Delivery</h2>
<p class="lead">Every Christmas order arrives gift-wrapped with our signature keepsake necklace included. Use code ST50 at checkout.</p>
<div class="countdown"><div><b id="cd-d">--</b><small>Days</small></div><div><b id="cd-h">--</b><small>Hours</small></div><div><b id="cd-m">--</b><small>Mins</small></div><div><b id="cd-s">--</b><small>Secs</small></div></div>
<div class="count-progress"><i id="countBar" style="width:40%"></i></div>
<div class="code-row"><span class="code-pill">CODE: ST50 — 50% OFF <button type="button" id="copyCode"><svg class="icon"><use href="#i-copy"/></svg> Copy</button></span></div>
<div class="xmas-perks"><span><svg class="icon"><use href="#i-gift"/></svg> Free gift wrapping</span><span><svg class="icon"><use href="#i-heart"/></svg> Free exclusive necklace</span><span><svg class="icon"><use href="#i-pen"/></svg> Handwritten note</span></div>
<div style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn btn-gold" href="shop.html"><svg class="icon"><use href="#i-gift"/></svg> Shop Gift Picks</a></div>
</div><div class="gift-cards">
<div class="gift"><div class="gift-ic"><svg class="icon"><use href="#i-snow"/></svg></div><p class="eyebrow">Under $70</p><h4>Stocking Stuffers</h4><p>Amunet ($59), Aegirion ($65), Acantha ($67) — small treasures, big glow.</p><a class="gift-link" href="shop.html">Shop now <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="gift"><div class="gift-ic"><svg class="icon"><use href="#i-heart"/></svg></div><p class="eyebrow">For Mom</p><h4>The Mother's Edit</h4><p>Timeless pieces she'll wear every day — and treasure forever.</p><a class="gift-link" href="shop.html">Shop now <svg class="icon"><use href="#i-arrow"/></svg></a></div>
<div class="gift"><div class="gift-ic"><svg class="icon"><use href="#i-star"/></svg></div><p class="eyebrow">Best Sellers</p><h4>Most Gifted</h4><p>Neith, Zephoria &amp; Asterienne — loved, worn, gifted with love.</p><a class="gift-link" href="shop.html">Shop now <svg class="icon"><use href="#i-arrow"/></svg></a></div>
</div></div></div>
<div class="how-grid">
<div class="how reveal"><div class="step-ic"><svg class="icon"><use href="#i-gift"/></svg></div><div><span class="step-no">Step 01</span><h4>Pick a treasure</h4><p>Choose from the Christmas Edit — every piece is gift-ready.</p></div></div>
<div class="how reveal"><div class="step-ic"><svg class="icon"><use href="#i-package"/></svg></div><div><span class="step-no">Step 02</span><h4>We wrap it with love</h4><p>Free signature wrapping + exclusive keepsake necklace in every box.</p></div></div>
<div class="how reveal"><div class="step-ic"><svg class="icon"><use href="#i-truck"/></svg></div><div><span class="step-no">Step 03</span><h4>Delivered by Christmas</h4><p>Order by Dec 18 for guaranteed holiday delivery (5–14 business days).</p></div></div>
</div></div></section>
<section class="section wrap"><div class="section-head reveal"><p class="eyebrow"><svg class="icon"><use href="#i-gift"/></svg> Christmas Picks</p><h2>Gift-Ready Treasures</h2><div class="ornament"><svg class="icon"><use href="#i-sparkle"/></svg></div></div><div class="products">{product_cards()}</div></section>
{trust()}{newsletter()}
"""

# ---------- ABOUT ----------
about_body = f"""
<section class="page-hero"><div class="wrap"><nav class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Our Story</span></nav><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-heart"/></svg> Our Story</p><h1>Treasures as <em>Fierce</em> as Your Glow</h1><p>Seraphina Treasures was born from a simple belief: the most precious treasure was never the jewelry — it has always been you.</p></div></section>
<section class="section wrap"><div class="split">
<div class="panel reveal"><p class="eyebrow"><svg class="icon"><use href="#i-sparkle"/></svg> 2026 Seraphina Collection</p><h2>Refined elegance, crafted to perfection</h2><p>Step into refined elegance with the 2026 Seraphina Collection — where every piece is crafted to perfection, designed to elevate your everyday style with timeless beauty and modern sophistication.</p><p>Each piece is crafted to reflect your style, presence, and personality — wear what moves you.</p><a class="btn btn-dark" href="shop.html"><svg class="icon"><use href="#i-gem"/></svg> Shop the Collection</a></div>
<div class="panel dark reveal"><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-gift"/></svg> The Exclusive Keepsake</p><h2>"The real treasure is you."</h2><p>Every package includes our signature keepsake necklace — featuring the Seraphina emblem and a hidden engraving on the reverse.</p><p>Because the most precious treasure was never the jewelry — it has always been you.</p><a class="btn btn-gold" href="christmas.html"><svg class="icon"><use href="#i-tree"/></svg> See Christmas Gifts</a></div>
</div></section>
{crafted()}
<section class="wrap split" style="padding-bottom:56px">
<div class="panel reveal"><p class="eyebrow"><svg class="icon"><use href="#i-shield"/></svg> Why Choose Us</p><h2>Why choose Seraphina Treasures?</h2><table class="vs-table"><tr><th>Seraphina Treasures <span class="vs-badge">Us</span></th><th>Other Brands <span class="vs-badge red">Them</span></th></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> High quality materials</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Inferior Materials</td></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> Reinforced corrosion resistance, environmentally friendly and recyclable</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Easy to break, unsustainable</td></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> Precision Craftsmanship — Thick plated layer for scratch resistance</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Poor Quality — Easy to fade, poor adhesion</td></tr><tr><td class="us"><svg class="icon ok"><use href="#i-check"/></svg> Safe for Skin — Surface light without nickel release, certificate authentication</td><td class="them"><svg class="icon no"><use href="#i-x"/></svg> Harmful Metals — Contains irritating metals, sensitizing</td></tr></table></div>
<div class="panel dark reveal"><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-heart"/></svg> Follow Us</p><h2>Daily updates, new arrivals &amp; styling inspiration</h2><p>Join our community for Christmas styling tips and early access to drops.</p><div class="social-btns"><a href="https://www.tiktok.com/@seraphinatreasures" target="_blank" rel="noopener"><svg class="icon"><use href="#i-tiktok"/></svg> TikTok</a><a href="https://www.instagram.com/theseraphina.co" target="_blank" rel="noopener"><svg class="icon"><use href="#i-insta"/></svg> Instagram</a></div></div>
</section>
{newsletter()}
"""

# ---------- FAQ ----------
faq_body = """
<section class="page-hero"><div class="wrap"><nav class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>FAQ</span></nav><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-shield"/></svg> Help Center</p><h1>Frequently Asked <em>Questions</em></h1><p>Shipping, returns, tracking &amp; Christmas delivery — everything you need to know.</p></div></section>
<section class="wrap" style="padding:48px 0;max-width:820px">
<div class="accordion reveal">
<details open><summary>How long is shipping? <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">5–14 business days fast shipping delivery. For Christmas, order by Dec 18 for guaranteed holiday delivery.</div></details>
<details><summary>How do I track my order? <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">Use Track Order with your order number — tracking updates are sent by email once your parcel ships. Need help? <a href="contact.html" style="color:var(--red);font-weight:700">Contact us</a>.</div></details>
<details><summary>What is the returns policy? <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">Easy returns — a £8 fee applies to all approved returns for processing costs. Every piece comes with a certificate of authenticity.</div></details>
<details><summary>Is the jewelry safe for skin? <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">Yes — surface light without nickel release, with certificate authentication. Reinforced corrosion resistance, environmentally friendly and recyclable.</div></details>
<details><summary>What is code ST50? <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">Limited Time Offer — Get 50% OFF with code ST50 at checkout. Special Promotion — Shop &amp; Save Today.</div></details>
<details><summary>What is included with every package? <svg class="icon icon-sm"><use href="#i-arrow"/></svg></summary><div class="body">The Seraphina Exclusive Necklace — a signature keepsake reserved exclusively for you, featuring the Seraphina emblem and hidden engraving: "The real treasure is you."</div></details>
</div>
<div style="text-align:center;margin-top:28px"><p style="color:var(--muted)">Still need help?</p><a class="btn btn-dark" href="contact.html" style="margin-top:12px"><svg class="icon"><use href="#i-mail"/></svg> Contact Us</a></div>
</section>
"""

# ---------- CONTACT ----------
contact_body = """
<section class="page-hero"><div class="wrap"><nav class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Contact</span></nav><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-mail"/></svg> We'd Love to Hear From You</p><h1>Contact <em>Seraphina</em></h1><p>Questions about an order, a gift, or Christmas delivery? Send us a message.</p></div></section>
<section class="wrap" style="padding:48px 0"><div class="split">
<div class="panel reveal"><p class="eyebrow"><svg class="icon"><use href="#i-mail"/></svg> Send a Message</p><h2>We reply within 1–2 business days</h2><form id="contactForm" style="margin-top:18px"><div class="form-grid"><div class="field"><label for="cf-name">Name</label><input id="cf-name" required placeholder="Your name"></div><div class="field"><label for="cf-email">Email</label><input id="cf-email" type="email" required placeholder="you@example.com"></div></div><div class="field" style="margin-top:14px"><label for="cf-topic">Topic</label><select id="cf-topic"><option>Order &amp; Tracking</option><option>Christmas Delivery</option><option>Returns</option><option>Product Question</option><option>Other</option></select></div><div class="field" style="margin-top:14px"><label for="cf-msg">Message</label><textarea id="cf-msg" required placeholder="How can we help?"></textarea></div><button class="btn btn-dark" type="submit" style="margin-top:18px;width:100%"><svg class="icon"><use href="#i-mail"/></svg> Send Message</button></form></div>
<div class="panel dark reveal"><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-bell"/></svg> Christmas Hours</p><h2>Order by Dec 18 for Christmas delivery</h2><p>Our team replies within 1–2 business days. For urgent order help, include your order number.</p><div class="social-btns"><a href="https://www.tiktok.com/@seraphinatreasures" target="_blank" rel="noopener"><svg class="icon"><use href="#i-tiktok"/></svg> TikTok</a><a href="https://www.instagram.com/theseraphina.co" target="_blank" rel="noopener"><svg class="icon"><use href="#i-insta"/></svg> Instagram</a></div><p style="margin-top:18px;font-size:13px;position:relative;z-index:2">Prefer browsing? <a href="shop.html" style="color:var(--gold2);font-weight:800">Shop All Treasures →</a></p></div>
</div></section>
"""

# ---------- CART ----------
cart_body = """
<section class="page-hero"><div class="wrap"><nav class="breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Cart</span></nav><p class="eyebrow" style="color:var(--gold2)"><svg class="icon"><use href="#i-bag"/></svg> Your Cart</p><h1>Your <em>Christmas</em> Cart</h1><p>Free gift wrapping + exclusive keepsake necklace included with every order.</p></div></section>
<section class="wrap"><div class="cart-layout">
<div>
<div class="cart-item reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-gold-floral-necklace_74dde68c-ccc3-4a65-bdbd-a9e3575a12a4_600x800_crop_center.jpg?v=1775877814" alt="Arelanthe" loading="lazy"><div style="flex:1"><h3>Arelanthe</h3><p style="color:var(--muted);font-size:13px">Necklace • Signature Piece • Gift Wrapped</p><p style="font-weight:800;color:var(--red);margin-top:8px">$73.00</p></div><div class="qty"><button data-qty="-" aria-label="Decrease">−</button><span id="qtyVal">1</span><button data-qty="+" aria-label="Increase">+</button></div></div>
<div class="cart-item reveal"><img src="https://seraphinatreasures.com/cdn/shop/files/seraphina-treasures-heart-pendant-necklace_600x800_crop_center.jpg?v=1775911751" alt="Amunet" loading="lazy"><div style="flex:1"><h3>Amunet</h3><p style="color:var(--muted);font-size:13px">Necklace • Stocking Stuffer • Gift Wrapped</p><p style="font-weight:800;color:var(--red);margin-top:8px">$59.00</p></div><div class="qty"><button data-qty="-" aria-label="Decrease">−</button><span>1</span><button data-qty="+" aria-label="Increase">+</button></div></div>
<div class="empty reveal"><svg class="icon"><use href="#i-gift"/></svg><h3 class="serif" style="color:var(--pine);font-size:22px">Add a little Christmas magic</h3><p style="color:var(--muted);margin:8px 0 18px">Your cart is ready for gift-ready treasures.</p><a class="btn btn-dark" href="shop.html"><svg class="icon"><use href="#i-gem"/></svg> Continue Shopping</a></div>
</div>
<aside class="cart-summary reveal"><h3 class="serif" style="color:var(--pine);font-size:22px;margin-bottom:12px">Order Summary</h3><div class="line"><span>Subtotal</span><span>$132.00</span></div><div class="line"><span>Gift wrapping</span><span style="color:var(--pine3);font-weight:800">FREE</span></div><div class="line"><span>Exclusive necklace</span><span style="color:var(--pine3);font-weight:800">FREE</span></div><div class="line"><span>Code ST50 (50% off)</span><span>−$66.00</span></div><div class="line total"><span>Total</span><span>$66.00</span></div><a class="btn btn-gold btn-block" href="shop.html" style="margin-top:16px"><svg class="icon"><use href="#i-bag"/></svg> Checkout</a><a class="btn btn-dark btn-block" href="shop.html" style="margin-top:10px">Continue Shopping</a><p style="font-size:12.5px;color:var(--muted);text-align:center;margin-top:12px;display:flex;align-items:center;justify-content:center;gap:6px"><svg class="icon icon-sm"><use href="#i-shield"/></svg> Secure checkout • Certified authentic</p></aside>
</div></section>
"""

pages = {
 "index.html": page("Home","home",index_body),
 "shop.html": page("Shop All Treasures","shop",shop_body),
 "product.html": page("Arelanthe — Product","shop",product_body),
 "christmas.html": page("Christmas Edit","christmas",christmas_body),
 "about.html": page("Our Story","about",about_body),
 "faq.html": page("FAQ","faq",faq_body),
 "contact.html": page("Contact","contact",contact_body),
 "cart.html": page("Cart","cart",cart_body),
}
for name,html in pages.items():
    with open(os.path.join(OUT,name),"w",encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {name} ({len(html)} bytes)")

# README
readme = """# Seraphina Treasures — Christmas 2026 (Multi-page, Optimized)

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
"""
with open(os.path.join(OUT,"README.md"),"w",encoding="utf-8") as f:
    f.write(readme)
print("wrote README.md")
