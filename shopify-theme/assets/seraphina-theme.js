/* Seraphina Treasures — Christmas 2026
   Upload to Shopify: Assets/seraphina-christmas.js
   Add before </body> in layout/theme.liquid:
   <script src="{{ 'seraphina-christmas.js' | asset_url }}" defer></script>
   NOTE: Countdown reads [data-target] from the section (YYYY-MM-DD).
   Cart count is demo-only — use Shopify cart drawer for production.
*/
let cart=0;try{cart=parseInt(localStorage.getItem('sera_cart')||'0')}catch(e){}
const cartCount=document.getElementById('cartCount'),cartCountM=document.getElementById('cartCountM');
function syncCart(){if(cartCount)cartCount.textContent=cart;if(cartCountM)cartCountM.textContent=cart;try{localStorage.setItem('sera_cart',cart)}catch(e){}}
syncCart();
/* SHOPIFY NOTE: the demo cart above only updates a number in localStorage.
   On a real store, replace the .add click handler with a Shopify AJAX cart call:
     fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},
       body:JSON.stringify({items:[{id: VARIANT_ID, quantity: 1}]})})
     .then(()=>fetch('/cart.js')).then(c=>{ ... update counts ... });
   Or simply let the theme's product form / cart drawer handle it.
*/
const toast=document.getElementById('toast'),toastText=document.getElementById('toastText');let toastTimer;
function showToast(msg){if(!toast)return;toastText.textContent=msg;toast.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>toast.classList.remove('show'),2200)}
/* Shopify AJAX cart — real add-to-cart */
async function refreshCartCount(){
  try{const r=await fetch('/cart.js');const c=await r.json();cart=c.item_count;syncCart();}catch(e){}
}
document.addEventListener('click',async e=>{
  const btn=e.target.closest('[data-add-variant]');if(!btn)return;
  e.preventDefault();
  const id=btn.dataset.addVariant, qty=parseInt(btn.dataset.qty||'1',10)||1;
  const label=btn.dataset.name||'Item';
  btn.disabled=true;
  try{
    const r=await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:[{id:Number(id),quantity:qty}]})});
    if(!r.ok)throw new Error('add failed');
    await refreshCartCount();
    showToast(label+' added to your cart');
    document.dispatchEvent(new CustomEvent('cart:updated'));
  }catch(err){ showToast('Sorry — could not add to cart. Try again.'); }
  finally{
    btn.disabled=false;
    const old=btn.innerHTML;
    btn.classList.add('added');
    btn.innerHTML='<svg class="icon"><use href="#i-check"/></svg> Added';
    setTimeout(()=>{btn.classList.remove('added');btn.innerHTML=old},1400);
  }
});
refreshCartCount();
document.addEventListener('cart:updated',refreshCartCount);
const menuBtn=document.getElementById('menuBtn'),drawer=document.getElementById('drawer'),overlay=document.getElementById('drawerOverlay'),closeDrawer=document.getElementById('closeDrawer');
function toggleDrawer(open){if(drawer)drawer.classList.toggle('open',open);if(overlay)overlay.classList.toggle('show',open);document.body.style.overflow=open?'hidden':''}
if(menuBtn)menuBtn.addEventListener('click',()=>toggleDrawer(true));
if(closeDrawer)closeDrawer.addEventListener('click',()=>toggleDrawer(false));
if(overlay)overlay.addEventListener('click',()=>toggleDrawer(false));
const header=document.getElementById('siteHeader');addEventListener('scroll',()=>header&&header.classList.toggle('scrolled',scrollY>10),{passive:true});
const copyBtn=document.getElementById('copyCode');
if(copyBtn)copyBtn.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('ST50');showToast('Code ST50 copied — 50% off at checkout')}catch(e){showToast('Your code is ST50 — 50% off at checkout')}});
function tick(){const el=document.getElementById('cd-d');if(!el)return;const now=new Date();const cd=document.querySelector('[data-target]');let target=cd&&cd.dataset.target?new Date(cd.dataset.target+'T00:00:00'):new Date(now.getFullYear(),11,25);if(!isNaN(target)&&now>target)target.setFullYear(target.getFullYear()+1);if(isNaN(target))target=new Date(now.getFullYear(),11,25);const start=new Date(target.getFullYear(),0,1);const diff=target-now;const d=Math.floor(diff/864e5),h=Math.floor(diff/36e5)%24,m=Math.floor(diff/6e4)%60,s=Math.floor(diff/1e3)%60;el.textContent=d;document.getElementById('cd-h').textContent=String(h).padStart(2,'0');document.getElementById('cd-m').textContent=String(m).padStart(2,'0');document.getElementById('cd-s').textContent=String(s).padStart(2,'0');const bar=document.getElementById('countBar');if(bar){const pct=Math.min(100,Math.max(0,((now-start)/(target-start))*100));bar.style.width=pct.toFixed(1)+'%'}}
tick();setInterval(tick,1000);
const newsForm=document.getElementById('newsForm');
if(newsForm)newsForm.addEventListener('submit',e=>{e.preventDefault();const m=document.getElementById('newsMsg');if(m)m.textContent='Welcome to Seraphina! Your 10% Christmas code is on its way.';showToast('Subscribed — check your inbox for 10% off');newsForm.reset()});
const contactForm=document.getElementById('contactForm');
if(contactForm)contactForm.addEventListener('submit',e=>{e.preventDefault();showToast('Message sent — we will reply within 1-2 business days');contactForm.reset()});
document.querySelectorAll('.filter-bar button').forEach(btn=>{
  btn.addEventListener('click',()=>{
    document.querySelectorAll('.filter-bar button').forEach(b=>b.classList.remove('active'));
    btn.classList.add('active');
    const f=(btn.dataset.filter||'all').toLowerCase();
    document.querySelectorAll('.product').forEach(card=>{
      const tags=(card.dataset.tags||'').toLowerCase();
      const price=parseFloat(card.dataset.price||'0');
      let show;
      if(f==='all') show=true;
      else if(f==='under70') show=tags.includes('under70')||tags.includes('under-70')||(price>0&&price<70);
      else show=tags.includes(f);
      card.classList.toggle('hidden',!show);
    });
  });
});
const reduceMotion=matchMedia('(prefers-reduced-motion: reduce)').matches;
const c=document.getElementById('snow');
if(c&&!reduceMotion){const ctx=c.getContext('2d');let W,H,flakes=[];function resize(){W=c.width=c.offsetWidth;H=c.height=c.offsetHeight;const n=W<640?35:70;flakes=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.2+.6,s:Math.random()*1+.4,o:Math.random()*.6+.3,ph:Math.random()*6.28}))}resize();addEventListener('resize',resize);(function loop(){ctx.clearRect(0,0,W,H);ctx.fillStyle='#fff';flakes.forEach(f=>{ctx.globalAlpha=f.o;ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,7);ctx.fill();f.y+=f.s;f.x+=Math.sin((f.y+f.ph*30)/30)*.4;if(f.y>H){f.y=-5;f.x=Math.random()*W}});requestAnimationFrame(loop)})()}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
/* PDP qty + thumbs */
document.querySelectorAll('[data-qty]').forEach(btn=>{btn.addEventListener('click',()=>{const out=document.getElementById('qtyVal');let v=parseInt(out.textContent||'1');v=btn.dataset.qty==='+'?v+1:Math.max(1,v-1);out.textContent=v})});
document.querySelectorAll('.thumbs button').forEach(b=>{b.addEventListener('click',()=>{document.querySelectorAll('.thumbs button').forEach(x=>x.classList.remove('active'));b.classList.add('active');const main=document.getElementById('pdpMain');if(main)main.src=b.dataset.src})});
