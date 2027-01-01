# -*- coding: utf-8 -*-
import os, re, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import FR, EN
E = html.escape

def fr_typo(s):
    # espaces insécables avant : ; ? ! » et après «
    s = re.sub(r' ([:;?!»])', '&nbsp;\\1', s)
    return s.replace('« ', '«&nbsp;')

def T(L, s):
    s = E(s, quote=False)
    return fr_typo(s) if L['lang'] == 'fr' else s

CSS = r"""
/* Layout: teal hero band with product mock, then light sections on a 1160px column; identity Ridgeline (Apex teal + Golden Poppy, IBM Plex) */
:root{
  --bg:#F3F7F8; --surface:#FFFFFF; --raised:#E1ECEE; --line:#CFDEE1;
  --fg:#004F60; --fg2:#1F6E7E; --muted:#3D5F66;
  --action:#004F60; --on-action:#F3F7F8;
  --gold:#FCC200; --on-gold:#00303A; --mist:#9CC3CA;
  --hero:#EAF2F4; --on-hero:#004F60; --on-hero-2:#1F6E7E; --hero-line:#C3D7DB; --hero-em:#004F60;
  --grid:rgba(0,79,96,.07); --trace:rgba(0,79,96,.42); --trace-2:rgba(0,79,96,.16); --gold-halo:rgba(252,194,0,.4);
  --band:#004F60; --on-band:#F3F7F8; --on-band-2:#B9D6DB; --band-line:#1F6E7E;
  --mk-frame:#B9D0D5; --mk-curve:#004F60; --mk-dot:#FCC200;
  --em-h:.32em; --em-b:.04em; --em-o:.5; --mock-shadow:0 24px 60px -28px rgba(0,79,96,.4);
  --sans:'IBM Plex Sans', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  --mono:'IBM Plex Mono', ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){
  --bg:#071C22; --surface:#0D2A32; --raised:#143843; --line:#24525C;
  --fg:#E8F1F3; --fg2:#9CC3CA; --muted:#8FB3B9;
  --action:#4FB3C1; --on-action:#071C22; --mist:#6E949B;
  --hero:#0B2730; --on-hero:#E8F1F3; --on-hero-2:#9CC3CA; --hero-line:#24525C; --hero-em:#FCC200; --grid:rgba(156,195,202,.06); --trace:rgba(79,179,193,.5); --trace-2:rgba(79,179,193,.2); --gold-halo:rgba(252,194,0,.2);
  --band:#0B2730; --on-band:#E8F1F3; --on-band-2:#9CC3CA; --band-line:#24525C; --mk-frame:#24525C; --mk-curve:#FCC200; --mk-dot:#F3F7F8;
  --em-h:3px; --em-b:-.02em; --em-o:.55; --mock-shadow:0 24px 60px -24px rgba(0,0,0,.45); color-scheme:dark } }
:root[data-theme="dark"]{
  --bg:#071C22; --surface:#0D2A32; --raised:#143843; --line:#24525C;
  --fg:#E8F1F3; --fg2:#9CC3CA; --muted:#8FB3B9;
  --action:#4FB3C1; --on-action:#071C22; --mist:#6E949B;
  --hero:#0B2730; --on-hero:#E8F1F3; --on-hero-2:#9CC3CA; --hero-line:#24525C; --hero-em:#FCC200; --grid:rgba(156,195,202,.06); --trace:rgba(79,179,193,.5); --trace-2:rgba(79,179,193,.2); --gold-halo:rgba(252,194,0,.2);
  --band:#0B2730; --on-band:#E8F1F3; --on-band-2:#9CC3CA; --band-line:#24525C; --mk-frame:#24525C; --mk-curve:#FCC200; --mk-dot:#F3F7F8;
  --em-h:3px; --em-b:-.02em; --em-o:.55; --mock-shadow:0 24px 60px -24px rgba(0,0,0,.45); color-scheme:dark }
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--sans);font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
.wrap{max-width:1160px;margin-inline:auto;padding-left:max(16px, env(safe-area-inset-left, 0px));padding-right:max(16px, env(safe-area-inset-right, 0px))}
h1,h2,h3{margin:0;text-wrap:balance;letter-spacing:-0.02em;line-height:1.15}
p{margin:0}
.eyebrow{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--fg2)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:12px 22px;border-radius:8px;font-weight:600;font-size:16px;text-decoration:none;border:1px solid transparent;cursor:pointer;font-family:inherit;transition:transform .15s ease, background-color .15s ease}
.btn:hover{transform:translateY(-1px)}
.btn-gold{background:var(--gold);color:var(--on-gold)}
.btn-ghost{border-color:var(--on-hero-2);color:var(--on-hero)}
.btn-ghost:hover{background:rgba(255,255,255,.06)}
.btn-action{background:var(--action);color:var(--on-action)}

/* header + hero */
.hero{background:var(--hero);color:var(--on-hero)}
.bar{position:sticky;top:env(safe-area-inset-top, 0px);z-index:20;background:var(--hero);color:var(--on-hero);border-bottom:1px solid var(--hero-line)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top, 0px);z-index:21;background:var(--hero)}
.top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-block:14px}
.nav .btn .s{display:none}
section,.hero-grid{scroll-margin-top:76px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--on-hero)}
.brand svg{width:38px;height:38px;flex:none}
.brand b{font-size:21px;letter-spacing:-.02em}
.brand svg rect{stroke:var(--mk-frame)}.brand svg path{stroke:var(--mk-curve)}.brand svg circle{fill:var(--mk-dot)}
.brand span{font-family:var(--mono);font-size:12px;letter-spacing:.35em;color:var(--on-hero-2);margin-left:2px}
.nav{display:flex;align-items:center;gap:26px;font-size:15px}
.nav a{text-decoration:none;color:var(--on-hero-2)}
.nav a:hover{color:var(--on-hero)}
.nav .btn{min-height:40px;padding:8px 16px;font-size:15px}
.lang{font-family:var(--mono);font-size:13px;letter-spacing:.1em;border:1px solid var(--hero-line);border-radius:6px;padding:5px 9px;background:transparent;color:var(--on-hero);cursor:pointer;text-decoration:none}
.nav .links{display:contents}
.nav a.btn-gold{color:var(--on-gold)}
@media (max-width:860px){.nav .links{display:none}}
@media (max-width:520px){.nav .btn .l{display:none}.nav .btn .s{display:inline}.nav{gap:10px}.brand b{font-size:19px}.brand svg{width:34px;height:34px}}
@media (max-width:380px){.nav{gap:6px}.nav .btn{padding-inline:12px}.top{gap:10px}}
@media (max-width:345px){.brand span{display:none}}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:56px;align-items:center;padding-block:64px 92px}
.hero h1{font-size:clamp(2.05rem,4.1vw,3.35rem);font-weight:700;margin-top:18px}
.hero h1 em{font-style:normal;color:var(--hero-em)}
.hero .eyebrow{color:var(--on-hero-2)}
.lead{font-size:clamp(1.05rem,1.6vw,1.22rem);color:var(--on-hero-2);margin-top:22px;max-width:56ch}
.ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.sectors{margin-top:30px;font-family:var(--mono);font-size:13px;letter-spacing:.06em;color:var(--on-hero-2)}
@media (max-width:900px){.hero-grid{grid-template-columns:minmax(0,1fr);gap:40px;padding-block:28px 64px}}

/* product mock */
.mock{background:var(--surface);color:var(--fg);border-radius:14px;padding:22px;box-shadow:var(--mock-shadow);border:1px solid var(--line)}
.mock-h{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:16px}
.mock-h b{font-size:16px}
.mock-h span{font-family:var(--mono);font-size:12px;color:var(--muted)}
.bars{display:grid;grid-template-columns:minmax(0,9.5em) minmax(0,1fr) 2.2em;gap:12px 12px;align-items:center;font-size:14px}
.bars .n{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.track{height:10px;border-radius:5px;background:var(--raised);overflow:hidden}
.track i{display:block;height:100%;border-radius:5px;background:var(--action)}
.bars .s{font-family:var(--mono);text-align:right;font-variant-numeric:tabular-nums}
.queue{margin-top:18px;padding-top:16px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:10px}
.queue .q{display:flex;justify-content:space-between;font-size:13px;color:var(--muted)}
.queue .q b{font-family:var(--mono);font-weight:500;color:var(--fg2)}
.ot{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:var(--raised);border-radius:8px;padding:10px 12px;font-size:14px}
.ot code{font-family:var(--mono);font-size:13px;color:var(--muted)}
.ot .t{flex:1 1 12em;min-width:0}
.chip{display:inline-flex;align-items:center;gap:6px;background:var(--gold);color:var(--on-gold);border-radius:999px;padding:3px 10px;font-size:13px;font-weight:600}

/* sections */
section{padding-block:88px}
.sec-head{display:flex;flex-direction:column;gap:14px;max-width:46rem}
.sec-head h2{font-size:clamp(1.7rem,3vw,2.4rem)}
.sec-head p{color:var(--muted);font-size:1.08rem}
.constats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:44px}
.constat{border-top:2px solid var(--line);padding-top:18px;display:flex;flex-direction:column;gap:8px}
.constat h3{font-size:1.15rem}
.constat p{color:var(--muted);font-size:16px}
.loop-h{margin-top:72px;display:flex;flex-direction:column;gap:8px}
.loop-h h3{font-size:1.45rem}
.loop-h p{color:var(--muted)}
.loop{display:flex;gap:10px;align-items:stretch;margin-top:26px}
.step{flex:1 1 0;min-width:0;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:18px;display:flex;flex-direction:column;gap:8px}
.step .where{align-self:flex-start;font-family:var(--mono);font-size:12px;letter-spacing:.08em;color:var(--fg2);background:var(--raised);border-radius:5px;padding:2px 8px}
.step.cmms .where{color:var(--muted);background:transparent;border:1px dashed var(--line)}
.step h4{margin:0;font-size:1.02rem;line-height:1.3}
.step p{font-size:14.5px;color:var(--muted);line-height:1.5}
.arr{flex:none;align-self:center;color:var(--fg2);width:22px;height:22px}
.return{margin-top:10px;display:flex;align-items:center;gap:12px;border:1px dashed var(--line);border-radius:12px;padding:14px 18px;color:var(--muted);font-size:15px}
.return svg{flex:none;width:22px;height:22px;color:var(--fg2)}
@media (max-width:860px){.constats{grid-template-columns:minmax(0,1fr)}.loop{flex-direction:column}.arr{transform:rotate(90deg)}}

.alt{background:var(--surface);border-block:1px solid var(--line)}
.features{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:44px}
.feat{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:26px;display:flex;flex-direction:column;gap:12px}
.feat .tag{align-self:flex-start;font-family:var(--mono);font-size:12.5px;color:var(--fg2);background:var(--raised);border-radius:6px;padding:3px 9px}
.feat h3{font-size:1.18rem}
.feat p{color:var(--muted);font-size:16px}
.feat.wide{grid-column:span 2;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}
.feat.wide .txt{display:flex;flex-direction:column;gap:12px}
.mini{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.mini > div{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:10px;display:flex;flex-direction:column;gap:6px}
.mini span{font-family:var(--mono);font-size:11.5px;color:var(--muted);letter-spacing:.04em}
.mini .track{height:8px}
.feat.link{position:relative}
.feat.link h3 a{color:inherit;text-decoration:none}
.feat.link h3 a::after{content:"";position:absolute;inset:0;border-radius:12px}
.feat.link h3 a:focus-visible{outline:none}
.feat.link:focus-within{outline:3px solid var(--gold);outline-offset:3px}
.feat .more{margin-top:auto;padding-top:2px;font-size:15px;font-weight:600;color:var(--fg2)}
.feat.wide .more{margin-top:2px}
.feat.link:hover h3{color:var(--fg2)}
@media (max-width:980px){.features{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.features{grid-template-columns:minmax(0,1fr)}.feat.wide{grid-column:auto;grid-template-columns:minmax(0,1fr)}}

.offers{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:44px}
.offer{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:26px;display:flex;flex-direction:column;gap:14px}
.offer h3{font-size:1.2rem}
.offer ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:9px}
.offer li{position:relative;padding-left:22px;color:var(--muted);font-size:16px}
.offer li::before{content:"";position:absolute;left:0;top:.62em;width:9px;height:9px;border-radius:2px;background:var(--gold)}
@media (max-width:760px){.offers{grid-template-columns:minmax(0,1fr)}}
.pilot{margin-top:20px;background:var(--band);color:var(--on-band);border-radius:16px;padding:36px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:36px;align-items:center}
.pilot h3{font-size:1.55rem}
.pilot p{color:var(--on-band-2);margin-top:10px}
.pilot .btn{margin-top:22px}
.pilot ol{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;counter-reset:s}
.pilot li{counter-increment:s;border-top:2px solid var(--band-line);padding-top:12px;font-size:15px;line-height:1.45}
.pilot li::before{content:counter(s, decimal-leading-zero);display:block;font-family:var(--mono);color:var(--gold);font-size:14px;margin-bottom:6px}
@media (max-width:860px){.pilot{grid-template-columns:minmax(0,1fr);padding:26px}.pilot ol{grid-template-columns:minmax(0,1fr)}}

.trust{background:var(--raised)}
.trust .wrap{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;padding-block:26px}
.trust div{display:flex;align-items:center;gap:10px;font-weight:500;font-size:15px}
.trust svg{flex:none;width:20px;height:20px;color:var(--fg2)}
@media (max-width:860px){.trust .wrap{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.trust .wrap{grid-template-columns:minmax(0,1fr)}}

.about{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:48px;align-items:start}
.about .body{display:flex;flex-direction:column;gap:14px;color:var(--muted);max-width:62ch}
.about .sign{font-family:var(--mono);font-size:13px;color:var(--fg2);letter-spacing:.04em}
@media (max-width:860px){.about{grid-template-columns:minmax(0,1fr);gap:20px}}

.contact{background:var(--band);color:var(--on-band)}
.contact .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:40px;align-items:center;padding-block:80px}
.contact .eyebrow{color:var(--on-band-2)}
.contact h2{font-size:clamp(1.7rem,3vw,2.4rem);margin-top:14px}
.contact p{color:var(--on-band-2);margin-top:14px;max-width:52ch}
.mail{background:rgba(255,255,255,.05);border:1px solid var(--band-line);border-radius:14px;padding:24px;display:flex;flex-direction:column;gap:14px}
.mail span{font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--on-band-2)}
.mail a.addr{font-family:var(--mono);font-size:clamp(1rem,2.2vw,1.25rem);color:var(--on-band);word-break:break-all;user-select:all}
.mail .row{display:flex;flex-wrap:wrap;gap:10px}
@media (max-width:860px){.contact .wrap{grid-template-columns:minmax(0,1fr);padding-block:60px}}
footer{padding-block:28px;font-size:13.5px;color:var(--muted)}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px}

/* ---------- motion: one staged load sequence in the hero, read like an instrument powering up ---------- */
@property --v{syntax:'<integer>';initial-value:0;inherits:false}
.hero{position:relative;overflow:hidden;isolation:isolate}
.hero::before{content:"";position:absolute;inset:0;z-index:-2;pointer-events:none;
  background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);
  background-size:56px 56px;background-position:-1px -1px;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 30%,#000 75%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 30%,#000 75%,transparent 100%)}
.trace{position:absolute;left:0;right:0;bottom:0;width:100%;height:30%;z-index:-1;pointer-events:none;overflow:visible}
/* the trace is revealed with a clip, not a stroke dash: dashes break when the line is stretched across very wide screens */
.trace path{fill:none;stroke:var(--trace);stroke-width:2;vector-effect:non-scaling-stroke;stroke-linejoin:round}
.trace path.ghost{stroke:var(--trace-2);stroke-width:1.5}
.peak{position:absolute;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--gold);z-index:-1;pointer-events:none}
.peak::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid var(--gold);opacity:0}
.hero .brand svg path{stroke-dasharray:1;stroke-dashoffset:0}

.mock .s{counter-reset:v var(--v);--v:var(--to)}
.mock .s::after{content:counter(v)}
.hero h1 em{position:relative;white-space:nowrap}
.hero h1 em::after{content:"";position:absolute;left:0;right:0;bottom:var(--em-b);height:var(--em-h);border-radius:2px;background:var(--gold);opacity:var(--em-o);transform-origin:left center;z-index:-1}
.chip{position:relative}
.chip::after{content:"";position:absolute;inset:-4px;border-radius:999px;border:2px solid var(--gold);opacity:0}

@media (prefers-reduced-motion: no-preference){
  .rv{animation:rise .7s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
  .top{animation:fade .5s ease-out both}
  .hero .brand svg path{animation:draw .9s .1s cubic-bezier(.6,0,.2,1) both}
  .hero h1{animation:rise .8s cubic-bezier(.2,.7,.2,1) both,wipe .9s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
  .hero h1 em{animation:signal .5s 1.35s ease-out both}
  .hero h1 em::after{animation:sweep .6s 1.45s cubic-bezier(.6,0,.2,1) both}
  .trace{animation:reveal 2s .2s cubic-bezier(.45,0,.2,1) both}
  .peak{animation:pop .4s 1.9s cubic-bezier(.3,1.6,.5,1) both}
  .peak::after{animation:ring 1.4s 2.1s ease-out 2}
  .mock{animation:lift .9s .35s cubic-bezier(.2,.7,.2,1) both}
  .track i{animation:fill 1s cubic-bezier(.25,.8,.25,1) both;animation-delay:var(--d,0ms)}
  .mock .s{animation:count 1s cubic-bezier(.25,.8,.25,1) both;animation-delay:var(--d,0ms)}
  .queue{animation:rise .6s 1.55s cubic-bezier(.2,.7,.2,1) both}
  .chip{animation:snap .45s 2.05s cubic-bezier(.3,1.6,.5,1) both}
  .chip::after{animation:ring 1s 2.4s ease-out 1}
  /* micro-interactions, kept quiet */
  html{scroll-behavior:smooth}
}
@media (max-width:900px){.peak{display:none}.trace{opacity:.6}}

@media (hover:hover) and (prefers-reduced-motion: no-preference){
  .feat,.offer,.step{transition:border-color .2s ease,transform .2s ease}
  .feat:hover,.offer:hover,.step:hover{border-color:var(--fg2);transform:translateY(-2px)}
  .btn-gold:hover{box-shadow:0 0 0 4px var(--gold-halo)}
}
@media (hover:none){.btn:hover{transform:none}}
/* section focus: the section you are reading is lit, the ones before and after recede (driven by FOCUS_JS) */
@media (prefers-reduced-motion: no-preference){
  .io-focus .focus{transition:opacity .7s ease,filter .7s ease;opacity:.28;filter:saturate(.3)}
  .io-focus .focus.in{opacity:1;filter:none}
}
/* mobile */
@media (max-width:640px){
  body{font-size:16px}
  section{padding-block:60px}
  .hero-grid{padding-block:28px 60px}
  .ctas .btn{flex:1 1 100%}
  .lead{margin-top:18px}
  .mock{padding:18px}
  .bars{grid-template-columns:minmax(0,8.2em) minmax(0,1fr) 2em;gap:10px}
  .constats{gap:22px;margin-top:32px}
  .loop-h{margin-top:52px}
  .features,.offers{margin-top:32px}
  .feat,.offer{padding:22px}
  .pilot{padding:22px}
  .contact .wrap{padding-block:52px}
  .mail .row .btn{flex:1 1 100%}
  footer .wrap{flex-direction:column}
}

@keyframes fade{from{opacity:0}}
@keyframes rise{from{opacity:0;transform:translateY(16px)}}
@keyframes wipe{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 -20% 0)}}
@keyframes draw{from{stroke-dashoffset:1}}
@keyframes reveal{from{clip-path:inset(-12px 100% -12px -12px)}to{clip-path:inset(-12px -12px -12px -12px)}}
@keyframes signal{from{color:var(--on-hero)}}
@keyframes sweep{from{transform:scaleX(0)}}
@keyframes lift{from{opacity:0;transform:translateY(28px) scale(.98)}}
@keyframes fill{from{width:0}}
@keyframes count{from{--v:0}}
@keyframes pop{from{transform:scale(0);opacity:0}}
@keyframes snap{from{transform:scale(.55);opacity:0}}
@keyframes ring{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(1.9)}}

@media (prefers-reduced-motion: reduce){*{transition:none!important}}
"""

MARK_H = '<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><rect x="1" y="1" width="62" height="62" rx="10" stroke="#1F6E7E" stroke-width="2"/><path pathLength="1" d="M8 50 L19 39 L26 44 L38 18 L46 31 L56 50" stroke="#FCC200" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="38" cy="18" r="4" fill="#F3F7F8"/></svg>'
TRACE = '<svg class="trace" viewBox="0 0 1440 400" preserveAspectRatio="none" aria-hidden="true"><path class="ghost" pathLength="1" d="M0 392 L130 380 L220 388 L340 360 L430 372 L560 340 L650 352 L770 300 L860 322 L980 286 L1080 310 L1200 276 L1310 300 L1440 284"/><path pathLength="1" d="M0 380 L140 366 L230 374 L360 344 L450 356 L590 318 L680 330 L792 133 L880 300 L1010 262 L1110 300 L1220 270 L1330 296 L1440 280"/></svg><span class="peak" style="left:55%;top:80%"></span>'
MARK = '<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><rect x="1" y="1" width="62" height="62" rx="10" stroke="#1F6E7E" stroke-width="2"/><path d="M8 50 L19 39 L26 44 L38 18 L46 31 L56 50" stroke="#FCC200" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="38" cy="18" r="4" fill="#F3F7F8"/></svg>'
ARR = '<svg class="arr" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12h15m-5-5 5 5-5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
RET = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20 7v4a4 4 0 0 1-4 4H5m4-4-4 4 4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.1 7.5 9.5 4.4-1.4 7.5-4.9 7.5-9.5V6L12 3Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="m8.8 12 2.2 2.2 4.4-4.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BARCOL = ['var(--gold)','var(--action)','var(--action)','var(--mist)']
IDS = ['concept','fonctionnalites','offre','contact']

def body(L, p, switch_html, mod_links=None, arts=None):
    t = lambda s: T(L, s)
    i = lambda n: p + n
    nav = ''.join(f'<a href="#{i(IDS[k])}">{t(L["nav"][k])}</a>' for k in range(3))
    mob = ''
    if mod_links:
        items = [(k + 1, L['features'][k][0], L['mods_blurb'][k], mod_links[k], '') for k in range(5)]
        dd, art_dd, mob = menus(t, L, items, ('#' + i(IDS[1]), ''), [('#' + i(IDS[0]), L['nav'][0], ''), ('#' + i(IDS[2]), L['nav'][2], '')], i, arts)
        nav = f'<a href="#{i(IDS[0])}">{t(L["nav"][0])}</a>{dd}<a href="#{i(IDS[2])}">{t(L["nav"][2])}</a>{art_dd}'
    bars = ''.join(f'<div class="n">{t(n)}</div><div class="track"><i style="width:{v}%;background:{BARCOL[k]};--d:{750+k*130}ms"></i></div><div class="s" style="--to:{v};--d:{750+k*130}ms"></div>' for k,(n,v) in enumerate(L['mock_rows']))
    constats = ''.join(f'<div class="constat"><h3>{t(a)}</h3><p>{t(b)}</p></div>' for a,b in L['constats'])
    steps=[]
    for k,(w,h,d) in enumerate(L['loop']):
        steps.append(f'<div class="step{" cmms" if k==0 else ""}"><span class="where">{t(w)}</span><h4>{t(h)}</h4><p>{t(d)}</p></div>')
    loop = ARR.join(steps)
    f = L['features']
    # with mod_links, each card's title links to its module page and the whole card is clickable
    ttl = lambda k, a: f'<a href="{mod_links[k]}">{t(a)}</a>' if mod_links else t(a)
    more = f'<span class="more" aria-hidden="true">{t(L["more"])} →</span>' if mod_links else ''
    fc = 'feat link' if mod_links else 'feat'
    feats = ''.join(f'<div class="{fc}"><span class="tag">{t(b)}</span><h3>{ttl(k, a)}</h3><p>{t(c)}</p>{more}</div>' for k,(a,b,c) in enumerate(f[:4]))
    mini = ''.join(f'<div><span>{t(n)}</span><div class="track"><i style="width:{v}%;background:{BARCOL[k]}"></i></div></div>' for k,(n,v) in enumerate(L['mock_rows'][:3]))
    feats += f'<div class="{fc} wide"><div class="txt"><span class="tag">{t(f[4][1])}</span><h3>{ttl(4, f[4][0])}</h3><p>{t(f[4][2])}</p>{more}</div><div class="mini" aria-hidden="true">{mini}</div></div>'
    offers = ''.join('<div class="offer"><h3>%s</h3><ul>%s</ul></div>' % (t(h), ''.join(f'<li>{t(x)}</li>' for x in items)) for h,items in L['offers'])
    psteps = ''.join(f'<li>{t(s)}</li>' for s in L['pilot_steps'])
    trust = ''.join(f'<div>{CHECK}<span>{t(s)}</span></div>' for s in L['trust'])
    about = ''.join(f'<p>{t(s)}</p>' for s in L['a_txt'])
    return f'''<header class="bar"><div class="wrap top"><a class="brand" href="#{i("top")}" aria-label="Summit RMS">{MARK_H}<b>Summit</b><span>RMS</span></a>
<nav class="nav"><span class="links">{nav}</span><a class="btn btn-gold" href="#{i("contact")}"><span class="l">{t(L["nav_cta"])}</span><span class="s">{t(L["nav_cta_short"])}</span></a>{switch_html}{mob}</nav></div></header>
<div class="hero">{TRACE}<div class="wrap">
<div class="hero-grid focus" id="{i("top")}"><div>
<div class="eyebrow rv" style="--d:150ms">{t(L["hero_eyebrow"])}</div>
<h1 style="--d:250ms">{t(L["h1_a"])}<em>{t(L["h1_em"])}</em>{t(L["h1_b"])}</h1>
<p class="lead rv" style="--d:520ms">{t(L["hero_lead"])}</p>
<div class="ctas rv" style="--d:660ms"><a class="btn btn-gold" href="#{i("contact")}">{t(L["cta1"])}</a><a class="btn btn-ghost" href="#{i("concept")}">{t(L["cta2"])}</a></div>
<p class="sectors rv" style="--d:800ms">{t(L["sectors"])}</p></div>
<div class="mock" role="img" aria-label="{E(L["mock_title"])}, {E(L["mock_tag"])}"><div class="mock-h"><b>{t(L["mock_title"])}</b><span>{t(L["mock_tag"])}</span></div>
<div class="bars">{bars}</div>
<div class="queue"><div class="q"><span>{t(L["mock_queue"])}</span><b>{t(L["mock_queue_n"])}</b></div>
<div class="ot"><code>{t(L["mock_ot"])}</code><span class="t">{t(L["mock_ot_txt"])}</span><span class="chip">{t(L["mock_chip"])}</span></div></div></div>
</div></div></div>
<main>
<section id="{i("concept")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(L["c_eyebrow"])}</div><h2>{t(L["c_h2"])}</h2></div>
<div class="constats">{constats}</div>
<div class="loop-h"><h3>{t(L["loop_h3"])}</h3><p>{t(L["loop_intro"])}</p></div>
<div class="loop">{loop}</div>
<div class="return">{RET}<span>{t(L["loop_return"])}</span></div>
</div></section>
<section class="alt" id="{i("fonctionnalites")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(L["f_eyebrow"])}</div><h2>{t(L["f_h2"])}</h2></div>
<div class="features">{feats}</div></div></section>
<section id="{i("offre")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(L["o_eyebrow"])}</div><h2>{t(L["o_h2"])}</h2><p>{t(L["o_intro"])}</p></div>
<div class="offers">{offers}</div>
<div class="pilot"><div><h3>{t(L["pilot_h3"])}</h3><p>{t(L["pilot_txt"])}</p><a class="btn btn-gold" href="#{i("contact")}">{t(L["pilot_cta"])}</a></div><ol>{psteps}</ol></div>
</div></section>
<div class="trust"><div class="wrap focus" data-fg="about">{trust}</div></div>
<section><div class="wrap about focus" data-fg="about">
<div class="sec-head"><div class="eyebrow">{t(L["a_eyebrow"])}</div><h2>{t(L["a_h2"])}</h2></div>
<div class="body">{about}<p class="sign">{t(L["a_sign"])}</p></div></div></section>
<section class="contact" id="{i("contact")}" style="padding-block:0"><div class="wrap focus">
<div><div class="eyebrow">{t(L["k_eyebrow"])}</div><h2>{t(L["k_h2"])}</h2><p>{t(L["k_txt"])}</p></div>
<div class="mail"><span>{t(L["k_label"])}</span><a class="addr" href="mailto:{L["email"]}">{L["email"]}</a>
<div class="row"><button class="btn btn-gold copy" type="button" id="{i("copy")}" data-email="{L["email"]}" data-done="{E(L["copied"])}">{t(L["copy"])}</button></div></div>
</div></section>
</main>
<footer><div class="wrap"><span>{t(L["foot"])}</span><span>© 2026 Apex Reliability · {t(L["nocookie"])}</span></div></footer>'''

CSS += r"""
/* header menu: modules dropdown (desktop) and menu sheet (phones), driven by MENU_JS */
.mm{position:relative;display:inline-flex}
.mm-b{display:inline-flex;align-items:center;gap:6px;font:inherit;color:var(--on-hero-2);background:none;border:0;padding:0;cursor:pointer}
.mm-b:hover,.mm-b[aria-expanded="true"]{color:var(--on-hero)}
.mm-b .chev{width:12px;height:12px;transition:transform .2s ease}
.mm-b[aria-expanded="true"] .chev{transform:rotate(180deg)}
.mm-p{position:absolute;top:calc(100% + 23px);left:50%;transform:translateX(-50%);width:410px;background:var(--hero);border:1px solid var(--hero-line);border-radius:14px;box-shadow:0 22px 48px rgba(0,32,40,.22);padding:8px;z-index:30;animation:mm-in .16s ease-out}
.mm-p[hidden],.mnav-p[hidden]{display:none}
@keyframes mm-in{from{opacity:0;margin-top:-4px}to{opacity:1;margin-top:0}}
.mm-h{margin:8px 10px 4px;font-family:var(--mono);font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--on-hero-2)}
.mm-list{list-style:none;margin:0;padding:0}
.nav .mm-list a{display:flex;gap:12px;align-items:baseline;padding:10px;border-radius:10px;text-decoration:none;color:var(--on-hero)}
.nav .mm-list a:hover,.nav .mm-list a:focus-visible{background:var(--hero-line);outline:none}
.nav .mm-list a{position:relative}
.nav .mm-list a[aria-current]::before{content:"";position:absolute;left:0;top:11px;bottom:11px;width:3px;border-radius:0 2px 2px 0;background:var(--gold)}
.mm-list .n{font-family:var(--mono);font-size:12px;letter-spacing:.06em;color:var(--on-hero-2);flex:none;min-width:1.7em}
.mm-list .t b{display:block;text-wrap:balance;font-weight:600;font-size:15px;line-height:1.3}
.mm-list .t small{display:block;font-size:13.5px;line-height:1.35;color:var(--on-hero-2);margin-top:2px}
.nav .mm-all{display:block;margin:6px 2px 2px;padding:11px 10px 8px;border-top:1px solid var(--hero-line);font-size:14px;color:var(--on-hero-2)}
.nav .mm-all:hover{color:var(--on-hero)}
.mnav{display:none}
.mnav-b{display:grid;place-items:center;width:40px;height:40px;border:1px solid var(--hero-line);border-radius:8px;background:transparent;color:var(--on-hero);cursor:pointer;padding:0}
.mnav-b svg{width:20px;height:20px}
.mnav-b .x,.mnav-b[aria-expanded="true"] .l{display:none}
.mnav-b[aria-expanded="true"] .x{display:block}
.mnav-p{position:absolute;left:0;right:0;top:100%;background:var(--hero);border-bottom:1px solid var(--hero-line);box-shadow:0 22px 36px rgba(0,32,40,.22);max-height:calc(100vh - 70px);max-height:calc(100dvh - 70px);overflow-y:auto;padding:6px 0 14px;animation:mm-in .16s ease-out}
.mnav-l{display:flex;flex-wrap:wrap;gap:4px 8px;padding:6px 0 10px;margin:0 0 6px;border-bottom:1px solid var(--hero-line);list-style:none}
.nav .mnav-l a{display:block;padding:10px;color:var(--on-hero);font-size:16px}
.mnav .mm-h{margin-inline:10px}
.mnav-a{margin-top:8px;padding-top:6px;border-top:1px solid var(--hero-line)}
@media (max-width:860px){.mnav{display:block}}
@media (prefers-reduced-motion: reduce){.mm-p,.mnav-p{animation:none}.mm-b .chev{transition:none}}
"""

MENU_JS = r"""
(function(){
  var open=null,hoverable=matchMedia('(hover: hover) and (pointer: fine)').matches;
  function panel(b){return document.getElementById(b.getAttribute('aria-controls'))}
  function set(b,on){b.setAttribute('aria-expanded',on?'true':'false');panel(b).hidden=!on;if(on){if(open&&open!==b)set(open,false);open=b}else if(open===b)open=null}
  [].slice.call(document.querySelectorAll('[data-menu]')).forEach(function(b){
    var w=b.parentNode,t=0,byHover=false;
    b.addEventListener('click',function(e){e.stopPropagation();var on=b.getAttribute('aria-expanded')==='true';if(on&&byHover){byHover=false;return}byHover=false;set(b,!on)});
    if(hoverable&&b.hasAttribute('data-hover')){
      w.addEventListener('mouseenter',function(){clearTimeout(t);if(b.getAttribute('aria-expanded')!=='true'){byHover=true;set(b,true)}});
      w.addEventListener('mouseleave',function(){clearTimeout(t);t=setTimeout(function(){byHover=false;set(b,false)},200)});
    }
    panel(b).addEventListener('click',function(e){if(e.target.closest('a'))set(b,false)});
  });
  document.addEventListener('click',function(e){if(open&&!open.parentNode.contains(e.target))set(open,false)});
  document.addEventListener('focusin',function(e){if(open&&!open.parentNode.contains(e.target))set(open,false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&open){var b=open;set(b,false);b.focus()}});
})();
"""
CHEV = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" aria-hidden="true"><g class="l" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></g><g class="x" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></g></svg>'

def menus(t, L, items, overview, sections, i, arts=None):
    """Header menus. items: (number, name, blurb, href, extra attributes) per module; sections: (href, label, extra
    attributes) for the phone sheet; arts: articles.for_menu(). Returns the features dropdown (it replaces the Features
    link), the articles dropdown (empty without arts) and the phone menu."""
    rows = ''.join(f'<li><a href="{h}"{x}><span class="n">{n:02d}</span><span class="t"><b>{t(a)}</b><small>{t(b)}</small></span></a></li>'
                   for n, a, b, h, x in items)
    ov_href, ov_x = overview
    dd = (f'<span class="mm"><button type="button" class="mm-b" data-menu data-hover aria-expanded="false" aria-controls="{i("mm-d")}">'
          f'{t(L["nav"][1])}{CHEV}</button>'
          f'<div class="mm-p" id="{i("mm-d")}" hidden><p class="mm-h">{t(L["mods_caption"])}</p><ul class="mm-list">{rows}</ul>'
          f'<a class="mm-all" href="{ov_href}"{ov_x}>{t(L["mods_all"])} →</a></div></span>')
    art_dd = art_mob = ''
    if arts:
        a_href, a_x = arts['all']
        sections = sections + [(a_href, L['nav_arts'], a_x)]
        a_rows = ''.join(f'<li><a href="{h}"{x}><span class="t"><b>{t(a)}</b><small>{t(b)}</small></span></a></li>' for a, b, h, x in arts['rows'])
        a_list = (f'<p class="mm-h">{t(L["arts_caption"])}</p><ul class="mm-list">{a_rows}</ul>'
                  f'<a class="mm-all" href="{a_href}"{a_x}>{t(L["arts_all"])} →</a>')
        art_dd = (f'<span class="mm"><button type="button" class="mm-b" data-menu data-hover aria-expanded="false" aria-controls="{i("mm-a")}">'
                  f'{t(L["nav_arts"])}{CHEV}</button><div class="mm-p" id="{i("mm-a")}" hidden>{a_list}</div></span>')
        art_mob = f'<div class="mnav-a">{a_list}</div>'
    secs = ''.join(f'<li><a href="{h}"{x}>{t(a)}</a></li>' for h, a, x in sections)
    mob = (f'<span class="mnav"><button type="button" class="mnav-b" data-menu aria-expanded="false" aria-controls="{i("mm-m")}" aria-label="{E(L["menu_label"])}">{BURGER}</button>'
           f'<div class="mnav-p" id="{i("mm-m")}" hidden><div class="wrap"><ul class="mnav-l">{secs}</ul>'
           f'<p class="mm-h">{t(L["mods_caption"])}</p><ul class="mm-list">{rows}</ul>'
           f'<a class="mm-all" href="{ov_href}"{ov_x}>{t(L["mods_all"])} →</a>{art_mob}</div></div></span>')
    return dd, art_dd, mob


FOCUS_JS = """
(function(){
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var root=document.documentElement,units={},order=[],vis=new Map(),cur=null,raf=0,th=[];
  [].slice.call(document.querySelectorAll('.focus')).forEach(function(el,i){
    var k=el.getAttribute('data-fg')||'s'+i,b=el.closest('section,.trust,.hero')||el;
    if(!units[k]){units[k]={els:[],blocks:[]};order.push(k)}
    units[k].els.push(el);units[k].blocks.push(b);
  });
  function update(){
    raf=0;
    var se=document.scrollingElement||root,top=0,bot,c,best=null,bd=Infinity;
    if(se.scrollHeight>innerHeight*1.2){
      /* the page scrolls in its own window: the reading line is the middle of the window, under the sticky bar */
      [].slice.call(document.querySelectorAll('.bar')).forEach(function(b){var r=b.getBoundingClientRect();if(r.height&&r.bottom>top)top=r.bottom});
      bot=innerHeight;
    }else{
      /* the page is shown at full height inside a host that scrolls it: use the part reported on screen */
      top=Infinity;bot=-Infinity;
      vis.forEach(function(r){if(r){if(r.top<top)top=r.top;if(r.bottom>bot)bot=r.bottom}});
      if(top===Infinity)return;
    }
    /* near the end of the page the reading line slides down, so the last section gets its turn;
       near the top it slides up, so the first section is lit at the top even in a tall window */
    var own=se.scrollHeight>innerHeight*1.2,half=(bot-top)/2,left=Math.max(0,se.scrollHeight-(own?scrollY+innerHeight:bot)),f=.5;
    if(own&&scrollY<half&&scrollY<=left)f=.05+.45*(scrollY/half);
    else if(left<half)f=.5+.45*(1-left/half);
    c=top+(bot-top)*f;
    order.forEach(function(k){units[k].blocks.forEach(function(b){
      var r=b.getBoundingClientRect();if(!r.height)return;
      var d=c<r.top?r.top-c:(c>r.bottom?c-r.bottom:0);if(d<bd){bd=d;best=k}
    })});
    if(best===null)return;
    if(best!==cur){order.forEach(function(k){units[k].els.forEach(function(el){el.classList.toggle('in',k===best)})});cur=best}
    if(!root.classList.contains('io-focus'))root.classList.add('io-focus');
  }
  function schedule(){if(!raf)raf=requestAnimationFrame(update)}
  for(var i=0;i<=100;i++)th.push(i/100);
  var io=new IntersectionObserver(function(es){es.forEach(function(e){vis.set(e.target,e.isIntersecting?e.intersectionRect:null)});schedule()},{threshold:th});
  [].slice.call(document.querySelectorAll('.bar,.hero,main>section,main>.trust,footer')).forEach(function(b){io.observe(b)});
  addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);
  update();
})();
"""
COPY_JS = """
document.querySelectorAll('.copy').forEach(function(b){b.addEventListener('click',function(){
  var e=b.getAttribute('data-email'),label=b.textContent;
  function done(){b.textContent=b.getAttribute('data-done');setTimeout(function(){b.textContent=label},2000)}
  function sel(){var a=b.closest('.mail').querySelector('.addr');var r=document.createRange();r.selectNodeContents(a);var s=window.getSelection();s.removeAllRanges();s.addRange(r)}
  try{navigator.clipboard.writeText(e).then(done,sel)}catch(x){sel()}
})});
"""
#: Plausible (cookieless, EU-hosted), added only to the published pages so previews are not counted.
ANALYTICS = '''<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://plausible.io/js/pa-k0SbRQ9Yq7ojhjcNcQBTv.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>'''

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">'
FAV = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FCC200'/%3E%3Cpath d='M10 48 L20 38 L27 43 L38 19 L46 31 L54 48' stroke='%23004F60' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"

FONT_FILES = [('IBM Plex Sans',w,f'ibm-plex-sans-latin-{w}-normal.woff2') for w in (400,500,600,700)] + [('IBM Plex Mono',w,f'ibm-plex-mono-latin-{w}-normal.woff2') for w in (400,500)]
LATIN = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
def self_fonts(prefix):
    pre = ''.join(f'<link rel="preload" href="{prefix}{f}" as="font" type="font/woff2" crossorigin>' for fam,w,f in FONT_FILES if w in (400,700) and 'Sans' in fam)
    faces = ''.join(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url({prefix}{f}) format('woff2');unicode-range:{LATIN}}}" for fam,w,f in FONT_FILES)
    return pre + f'<style>{faces}</style>'

def site_page(L, other_href, self_url, other_url, other_lang, with_switch=True, fonts=None, og_image=None, mod_links=None, analytics=False, arts=None):
    sw = '' if not with_switch else f'<a class="lang" href="{other_href}" hreflang="{other_lang}" lang="{other_lang}" title="{E(L["switch_title"])}">{L["switch_label"]}</a>'
    return f'''<!doctype html>
<html lang="{L["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(L["meta_title"])}</title>
<meta name="description" content="{E(L["meta_desc"])}">
<link rel="canonical" href="{self_url}">
<link rel="alternate" hreflang="{L["lang"]}" href="{self_url}">
<link rel="alternate" hreflang="{other_lang}" href="{other_url}">
<link rel="alternate" hreflang="x-default" href="https://summit-reliability.fr/">
<meta property="og:title" content="{E(L["meta_title"])}">
<meta property="og:description" content="{E(L["meta_desc"])}">
<meta property="og:url" content="{self_url}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#EAF2F4" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0B2730" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}">
{f'<meta property="og:image" content="{og_image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">' if og_image else ''}
{fonts if fonts is not None else FONTS}
<style>{CSS}</style>
{ANALYTICS if analytics else ''}
</head>
<body>
{body(L, "", sw, mod_links, arts)}
<script>{COPY_JS}{FOCUS_JS}{MENU_JS if mod_links else ''}</script>
</body>
</html>
'''

