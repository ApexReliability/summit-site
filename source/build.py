# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from common import E, T
OUT = sys.argv[1]
# --with-modules: the module pages go online too, linked from the home feature cards and listed in the sitemap
WITH_MODULES = '--with-modules' in sys.argv
os.makedirs(os.path.join(OUT,'site','en'), exist_ok=True)
open(os.path.join(OUT,'site','index.html'),'w').write(site_page(FR,'en/index.html','https://summit-reliability.fr/','https://summit-reliability.fr/en/','en'))
open(os.path.join(OUT,'site','en','index.html'),'w').write(site_page(EN,'../index.html','https://summit-reliability.fr/en/','https://summit-reliability.fr/','fr'))

# preview: desktop view (both languages, toggle) + phone view (iframes of the real pages)
def sw_btn(L, target):
    return f'<button class="lang" type="button" data-set-lang="{target}" title="{E(L["switch_title"])}">{L["switch_label"]}</button>'
frame_fr = E(site_page(FR,'#','https://summit-reliability.fr/','https://summit-reliability.fr/en/','en', False), quote=True)
frame_en = E(site_page(EN,'#','https://summit-reliability.fr/en/','https://summit-reliability.fr/','fr', False), quote=True)
PV_CSS = """
.pv{position:fixed;z-index:50;left:50%;transform:translateX(-50%);bottom:calc(16px + env(safe-area-inset-bottom, 0px));display:flex;gap:4px;padding:5px;border-radius:999px;background:var(--surface);border:1px solid var(--line);box-shadow:0 10px 30px -10px rgba(0,0,0,.35);font-family:var(--sans)}
.pv button{border:0;background:transparent;color:var(--fg);font:600 14px/1 var(--sans);padding:10px 16px;border-radius:999px;cursor:pointer}
.pv button[aria-pressed="true"]{background:var(--action);color:var(--on-action)}
.pv .sep{width:1px;background:var(--line);margin:6px 4px}
@media (max-width:700px){.pv .dev{display:none}.pv .sep{display:none}.pv button{padding:10px 13px}}
.phone-view{min-height:100vh;background:var(--raised);display:flex;flex-direction:column;align-items:center;gap:16px;padding-block:32px 110px;padding-left:max(16px, env(safe-area-inset-left, 0px));padding-right:max(16px, env(safe-area-inset-right, 0px))}
.phone-view p{margin:0;font-family:var(--mono);font-size:13px;color:var(--muted);text-align:center}
.phone{width:412px;max-width:100%;height:min(844px, calc(100vh - 170px));min-height:560px;border-radius:46px;border:11px solid #0B1A1F;background:#0B1A1F;box-shadow:0 30px 70px -30px rgba(0,0,0,.5);overflow:hidden}
.phone iframe{width:100%;height:100%;border:0;border-radius:35px;display:block;background:#F3F7F8}
"""
prev = f'''<title>Summit RMS site</title>
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS}
<style>{CSS}{PV_CSS}</style>
<div id="pv-desktop">
<div data-lang="fr" lang="fr">{body(FR, "fr-", sw_btn(FR,"en"))}</div>
<div data-lang="en" lang="en" hidden>{body(EN, "en-", sw_btn(EN,"fr"))}</div>
</div>
<div id="pv-mobile" class="phone-view" hidden>
<div class="phone"><iframe data-lang-frame="fr" title="Aperçu mobile, français" srcdoc="{frame_fr}"></iframe><iframe data-lang-frame="en" title="Mobile preview, English" srcdoc="{frame_en}" hidden></iframe></div>
<p>390 px · {E("vue mobile / mobile view")}</p>
</div>
<div class="pv" role="toolbar" aria-label="Preview">
<button type="button" data-pv-lang="fr" aria-pressed="true">FR</button><button type="button" data-pv-lang="en" aria-pressed="false">EN</button>
<span class="sep"></span>
<button type="button" class="dev" data-pv-dev="desktop" aria-pressed="true">Desktop</button><button type="button" class="dev" data-pv-dev="mobile" aria-pressed="false">Mobile</button>
<span class="sep"></span>
<button type="button" data-pv-theme="light" aria-pressed="false" aria-label="Light mode">Light</button><button type="button" data-pv-theme="dark" aria-pressed="false" aria-label="Dark mode">Dark</button>
</div>
<script>
var pvLang='fr',pvDev='desktop';
function press(attr,val){{document.querySelectorAll('['+attr+']').forEach(function(b){{b.setAttribute('aria-pressed',String(b.getAttribute(attr)===val))}})}}
function setLang(l){{pvLang=l;document.querySelectorAll('[data-lang]').forEach(function(d){{d.hidden=d.getAttribute('data-lang')!==l}});
  document.querySelectorAll('[data-lang-frame]').forEach(function(f){{f.hidden=f.getAttribute('data-lang-frame')!==l}});
  document.documentElement.lang=l;press('data-pv-lang',l);try{{localStorage.setItem('lang',l)}}catch(e){{}}}}
function setDev(d){{pvDev=d;document.getElementById('pv-desktop').hidden=d!=='desktop';document.getElementById('pv-mobile').hidden=d!=='mobile';press('data-pv-dev',d);window.scrollTo(0,0)}}
document.querySelectorAll('[data-set-lang]').forEach(function(b){{b.addEventListener('click',function(){{setLang(b.getAttribute('data-set-lang'));window.scrollTo(0,0)}})}});
document.querySelectorAll('[data-pv-lang]').forEach(function(b){{b.addEventListener('click',function(){{setLang(b.getAttribute('data-pv-lang'))}})}});
document.querySelectorAll('[data-pv-dev]').forEach(function(b){{b.addEventListener('click',function(){{setDev(b.getAttribute('data-pv-dev'))}})}});
try{{var s=localStorage.getItem('lang');if(s==='en')setLang('en')}}catch(e){{}}
function setTheme(t){{document.documentElement.setAttribute('data-theme',t);document.querySelectorAll('[data-lang-frame]').forEach(function(f){{try{{f.contentDocument.documentElement.setAttribute('data-theme',t)}}catch(e){{}}}});press('data-pv-theme',t)}}
document.querySelectorAll('[data-pv-theme]').forEach(function(b){{b.addEventListener('click',function(){{setTheme(b.getAttribute('data-pv-theme'))}})}});
document.querySelectorAll('[data-lang-frame]').forEach(function(f){{f.addEventListener('load',function(){{var t=document.documentElement.getAttribute('data-theme');if(t)try{{f.contentDocument.documentElement.setAttribute('data-theme',t)}}catch(e){{}}}})}});
press('data-pv-theme',matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
{COPY_JS}{FOCUS_JS}
</script>
'''
open(os.path.join(OUT,'preview.html'),'w').write(prev)
print('built')

# ---- deploy folder (what goes online): self-hosted fonts, clean URLs, sitemap, robots, 404, share images
import shutil
DEP = os.path.join(OUT, 'deploy')
FONT_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
SITE = 'https://summit-reliability.fr/'
if os.path.isdir(DEP): shutil.rmtree(DEP)
os.makedirs(os.path.join(DEP, 'en'))
shutil.copytree(FONT_SRC, os.path.join(DEP, 'fonts'))
ML = {'fr': None, 'en': None}
MOD_URLS = ''
if WITH_MODULES:
    import modpages as MP
    assert MP.available() == MP.ORDER, 'all five module files are needed to go online'
    ML = {lg: ['modules/' + MP.REG[k]['slug'][lg] + '/' for k in MP.ORDER] for lg in ('fr', 'en')}
    for k in MP.ORDER:
        for lg in ('fr', 'en'):
            d = os.path.join(DEP, 'modules' if lg == 'fr' else 'en/modules', MP.REG[k]['slug'][lg])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w').write(MP.page(k, lg, analytics=True))
        fu, eu = SITE + 'modules/' + MP.REG[k]['slug']['fr'] + '/', SITE + 'en/modules/' + MP.REG[k]['slug']['en'] + '/'
        alt = f'<xhtml:link rel="alternate" hreflang="fr" href="{fu}"/><xhtml:link rel="alternate" hreflang="en" href="{eu}"/><xhtml:link rel="alternate" hreflang="x-default" href="{fu}"/>'
        MOD_URLS += f'<url><loc>{fu}</loc>{alt}</url>\n<url><loc>{eu}</loc>{alt}</url>\n'
    # articles: /articles/<slug>/ and /en/articles/<slug>/, linked from their module page
    import artpages as AP
    for k in AP.ARTS:
        A = AP.load(k)
        fu, eu = SITE + 'articles/' + A.FR['slug'] + '/', SITE + 'en/articles/' + A.EN['slug'] + '/'
        for lg, L in (('fr', A.FR), ('en', A.EN)):
            d = os.path.join(DEP, 'articles' if lg == 'fr' else 'en/articles', L['slug'])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w').write(AP.page(k, lg, analytics=True))
        alt = f'<xhtml:link rel="alternate" hreflang="fr" href="{fu}"/><xhtml:link rel="alternate" hreflang="en" href="{eu}"/><xhtml:link rel="alternate" hreflang="x-default" href="{fu}"/>'
        MOD_URLS += f'<url><loc>{fu}</loc><lastmod>{AP.ARTS[k]["date"]}</lastmod>{alt}</url>\n<url><loc>{eu}</loc><lastmod>{AP.ARTS[k]["date"]}</lastmod>{alt}</url>\n'
open(os.path.join(DEP,'index.html'),'w').write(site_page(FR,'en/',SITE,SITE+'en/','en', fonts=self_fonts('fonts/'), og_image=SITE+'og-fr.png', mod_links=ML['fr'], analytics=True))
open(os.path.join(DEP,'en','index.html'),'w').write(site_page(EN,'../',SITE+'en/',SITE,'fr', fonts=self_fonts('../fonts/'), og_image=SITE+'og-en.png', mod_links=ML['en'], analytics=True))
open(os.path.join(DEP,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nDisallow: /source/\n\nSitemap: {SITE}sitemap.xml\n')
open(os.path.join(DEP,'sitemap.xml'),'w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
<url><loc>{SITE}</loc><xhtml:link rel="alternate" hreflang="fr" href="{SITE}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}en/"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}"/></url>
<url><loc>{SITE}en/</loc><xhtml:link rel="alternate" hreflang="fr" href="{SITE}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}en/"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}"/></url>
{MOD_URLS}</urlset>
''')
open(os.path.join(DEP,'404.html'),'w').write(f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Page introuvable · Page not found · Summit RMS</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{FAV}">
{self_fonts('/fonts/')}
<style>{CSS}
.nf{{min-height:calc(100vh - 140px);display:flex;align-items:center}}
.nf>.wrap{{width:100%}}
.nf h1{{font-size:clamp(30px,4vw,44px);line-height:1.15;color:var(--fg);margin:14px 0 10px}}
.nf p{{color:var(--fg2);margin:0 0 6px}}
.nf .row{{display:flex;gap:16px;flex-wrap:wrap;align-items:center;margin-top:26px}}
.nf .row a:not(.btn){{color:var(--fg)}}</style>
{ANALYTICS}
</head>
<body>
<header class="bar"><div class="wrap top"><a class="brand" href="/" aria-label="Summit RMS">{MARK_H}<b>Summit</b><span>RMS</span></a></div></header>
<main class="nf"><div class="wrap">
<div class="eyebrow">Erreur 404 · Error 404</div>
<h1>Cette page n'existe pas.</h1>
<p lang="en">This page does not exist.</p>
<div class="row"><a class="btn btn-gold" href="/">Retour à l'accueil</a><a href="/en/" lang="en">Go to the English home page</a></div>
</div></main>
</body>
</html>
''')
open(os.path.join(DEP,'CNAME'),'w').write('summit-reliability.fr\n')
open(os.path.join(DEP,'.nojekyll'),'w').write('')
