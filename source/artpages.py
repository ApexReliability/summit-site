# -*- coding: utf-8 -*-
"""Article pages (MKT-09): long-read articles in French and English, with the same header, hero band, contact band
and footer as the module pages, a reading column with a contents list, and Article + FAQPage structured data.

Build:   python3 artpages.py OUT
Output:
  OUT/www/articles/<slug>/index.html       French page
  OUT/www/en/articles/<slug>/index.html    English page
  OUT/www/fonts/                           self-hosted fonts, as on the live site
  OUT/article-preview.html                 single-file preview (FR/EN, light/dark), Google Fonts, no analytics

Each article's content lives in arts/a_<key>.py; build.py --with-modules puts the listed ARTS online and in the sitemap.
"""
import os, sys, re, json, shutil, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, '..', '..', 'source')):
    if os.path.exists(os.path.join(p, 'common.py')):
        sys.path.insert(0, os.path.abspath(p)); break
sys.path.insert(0, HERE)
from common import CSS, MARK_H, COPY_JS, MENU_JS, FONTS, FAV, ANALYTICS, menus, self_fonts, T, E
from content import FR as HOME_FR, EN as HOME_EN
from modpages import REG, ORDER, MP_CSS

SITE = 'https://summit-reliability.fr/'
ARTS = {
 'stock': dict(date='2027-01-01', shown=dict(fr='janvier 2027', en='January 2027')),
}
UI = {
 'fr': dict(home="Accueil", crumb="Fil d'Ariane", article="Article", read=lambda n: f"{n} min de lecture",
            toc_label="Sommaire de l'article", box_tag="Summit RMS"),
 'en': dict(home="Home", crumb="Breadcrumb", article="Article", read=lambda n: f"{n} min read",
            toc_label="Article contents", box_tag="Summit RMS"),
}

AR_CSS = r"""
/* ---------- article pages: hero band without mock, then a reading column with a sticky contents list ---------- */
.ar-hero{max-width:52rem;padding-block:40px 72px}
.ar-hero h1{font-size:clamp(1.95rem,3.6vw,2.9rem);margin-top:14px}
.ar-hero .eyebrow{margin-top:22px}
.ar-meta{margin-top:22px;font-family:var(--mono);font-size:13px;color:var(--on-hero-2)}
.ar-main{padding-block:64px 88px}
.ar-grid{display:grid;grid-template-columns:230px minmax(0,46rem);gap:64px;align-items:start;justify-content:center}
.ar-toc{position:sticky;top:96px;font-size:14.5px}
.ar-toc summary{list-style:none;font-family:var(--mono);font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--fg2);padding-bottom:10px;pointer-events:none}
.ar-toc summary::-webkit-details-marker{display:none}
.ar-toc ol{list-style:none;margin:0;padding:0;border-left:1px solid var(--line)}
.ar-toc a{display:block;padding:7px 0 7px 14px;margin-left:-1px;border-left:2px solid transparent;color:var(--muted);text-decoration:none;line-height:1.4}
.ar-toc a:hover{color:var(--fg);border-left-color:var(--mist)}
.ar-toc a[aria-current="true"]{color:var(--fg);border-left-color:var(--gold);font-weight:600}
.ar-body{font-size:17.5px;line-height:1.7;min-width:0}
.ar-body h2{font-size:clamp(1.4rem,2.3vw,1.8rem);margin-top:56px;scroll-margin-top:88px}
.ar-body > h2:first-child{margin-top:0}
.ar-body p{margin-top:16px}
.ar-body a:not(.btn){color:var(--fg2);text-underline-offset:3px}
.ar-body a:not(.btn):hover{color:var(--fg)}
.ar-body strong{font-weight:600}
.ar-formula{margin:22px 0 6px;padding:16px 20px;border-left:3px solid var(--gold);background:var(--raised);border-radius:0 10px 10px 0;font-family:var(--mono);font-size:16px;color:var(--fg);overflow-wrap:anywhere}
.ar-code{margin:18px 0 6px;padding:14px 18px;border:1px solid var(--line);background:var(--surface);border-radius:10px;font-family:var(--mono);font-size:15px;overflow-x:auto}
.ar-code code{font-family:inherit}
.ar-fig{margin:24px 0 8px;overflow-x:auto}
.ar-fig table{width:100%;border-collapse:collapse;background:var(--surface);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:15.5px;line-height:1.45}
.ar-fig th,.ar-fig td{padding:12px 16px;text-align:left;border-top:1px solid var(--line);vertical-align:top}
.ar-fig thead th{border-top:0;background:var(--raised);font-weight:600;color:var(--fg)}
.ar-fig td{color:var(--muted)}
.ar-fig td:first-child{color:var(--fg);font-weight:600}
.ar-fig .n{text-align:right;white-space:nowrap}
.ar-fig td.n{font-family:var(--mono);font-variant-numeric:tabular-nums;color:var(--fg)}
.ar-fig table.narrow{width:auto;min-width:min(100%,30rem)}
.ar-fig figcaption{margin-top:10px;font-size:14px;color:var(--muted);line-height:1.5}
.ar-list{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-direction:column;gap:14px}
.ar-list li{position:relative;padding-left:24px}
.ar-list li::before{content:"";position:absolute;left:0;top:.62em;width:10px;height:10px;border-radius:2px;background:var(--gold)}
.ar-box{margin-top:56px;padding:28px 30px;background:var(--surface);border:1px solid var(--line);border-radius:14px;box-shadow:var(--mock-shadow)}
.ar-box .tag{font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--fg2)}
.ar-box h2{margin-top:10px;scroll-margin-top:88px}
.ar-box p{color:var(--muted);font-size:16.5px}
.ar-box .btn{margin-top:22px}
.ar-faq{margin-top:56px}
.ar-faq h2{margin-bottom:18px}
@media (max-width:980px){
  .ar-grid{grid-template-columns:minmax(0,1fr);gap:28px}
  .ar-toc{position:static;border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:14px 18px}
  .ar-toc summary{pointer-events:auto;cursor:pointer;padding-bottom:0;display:flex;justify-content:space-between;align-items:center}
  .ar-toc summary::after{content:"";width:9px;height:9px;border-right:2px solid var(--fg2);border-bottom:2px solid var(--fg2);transform:translateY(-3px) rotate(45deg);transition:transform .2s ease}
  .ar-toc[open] summary::after{transform:translateY(2px) rotate(-135deg)}
  .ar-toc[open] ol{margin-top:12px}
}
@media (max-width:640px){
  .ar-hero{padding-block:24px 52px}
  .ar-main{padding-block:36px 64px}
  .ar-body{font-size:17px}
  .ar-box{padding:22px 20px}
  .ar-fig table{font-size:14.5px}
  .ar-fig th,.ar-fig td{padding:10px 9px}
  .ar-formula{font-size:15px;padding:14px 16px}
}
"""

# the contents list follows the reading position; on phones it opens on demand (closed by default below 980px)
AR_JS = r"""
(function(){
  var wide=matchMedia('(min-width: 981px)');
  [].forEach.call(document.querySelectorAll('.ar-toc'),function(toc){
    if(wide.matches)toc.open=true;
    var links=[].slice.call(toc.querySelectorAll('a')),heads=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});
    function on(){if(!toc.offsetParent)return;var y=innerHeight*.3,k=0;heads.forEach(function(h,i){if(h&&h.getBoundingClientRect().top<y)k=i});
      links.forEach(function(a,i){a.setAttribute('aria-current',i===k?'true':'false')})}
    addEventListener('scroll',on,{passive:true});on();
    links.forEach(function(a){a.addEventListener('click',function(){if(!wide.matches)toc.open=false})});
  });
})();
"""


def load(key):
    return importlib.import_module('arts.a_' + key)


def inline(s, lang, lk):
    """Escape and set French typography, then **bold** and [label](module key | https URL)."""
    s = T({'lang': lang}, s)
    if lang == 'fr':
        s = s.replace(' %', '&nbsp;%').replace('\u00a0', '&nbsp;')
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    def link(m):
        label, target = m.group(1), m.group(2)
        href = target if target.startswith('http') else lk['mod'](target)
        return f'<a href="{href}">{label}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)


def links(key, lang, preview):
    root = '../../' if lang == 'fr' else '../../../'
    home = root if lang == 'fr' else root + 'en/'
    def mod(k, lg=lang):
        return root + ('modules/' if lg == 'fr' else 'en/modules/') + REG[k]['slug'][lg] + '/'
    other = 'en' if lang == 'fr' else 'fr'
    A = load(key)
    other_href = root + ('en/articles/' if other == 'en' else 'articles/') + getattr(A, other.upper())['slug'] + '/'
    if preview:
        return dict(home='#', mod=lambda k, lg=lang: '#', other='#', fonts=None)
    return dict(home=home, mod=mod, other=other_href, fonts=root + 'fonts/')


def words(L):
    parts = [L['h1'], L['lead']]
    for b in L['body']:
        k = b[0]
        if k == 'h2': parts.append(b[2])
        elif k in ('p', 'formula', 'code'): parts.append(b[1])
        elif k == 'table': parts += b[1] + [v for r in b[2] for v in r] + [b[3]]
        elif k == 'ul': parts += b[1]
        elif k == 'box': parts += [b[2]] + b[3]
    parts += [q + ' ' + a for q, a in L['faq']]
    return len(re.findall(r'\w+', ' '.join(parts)))


def markup(key, lang, preview=False, p=''):
    A = load(key); L = getattr(A, lang.upper()); U = UI[lang]
    H = HOME_FR if lang == 'fr' else HOME_EN
    t = lambda s: T({'lang': lang}, s).replace('"', '&quot;')
    lk = links(key, lang, preview)
    home, mod = lk['home'], lk['mod']
    x = lambda s: inline(s, lang, lk)
    i = lambda n: p + n
    hm = ' data-home' if preview else ''
    other = 'en' if lang == 'fr' else 'fr'
    sw = f'<a class="lang" href="{lk["other"]}" hreflang="{other}" lang="{other}" title="{E(H["switch_title"])}">{H["switch_label"]}</a>'
    items = [(REG[k]['num'], REG[k]['name'][lang], H['mods_blurb'][n], mod(k), '') for n, k in enumerate(ORDER)]
    dd, mob = menus(t, H, items, (f'{home}#fonctionnalites', hm),
                    [(f'{home}#concept', H['nav'][0], hm), (f'{home}#offre', H['nav'][2], hm)], i)
    nav = f'<a href="{home}#concept"{hm}>{t(H["nav"][0])}</a>{dd}<a href="{home}#offre"{hm}>{t(H["nav"][2])}</a>'

    out, toc = [], []
    for b in L['body']:
        kind = b[0]
        if kind == 'h2':
            toc.append((b[1], b[2])); out.append(f'<h2 id="{i(b[1])}">{x(b[2])}</h2>')
        elif kind == 'p':
            out.append(f'<p>{x(b[1])}</p>')
        elif kind == 'formula':
            out.append(f'<p class="ar-formula">{x(b[1])}</p>')
        elif kind == 'code':
            out.append(f'<pre class="ar-code"><code>{E(b[1])}</code></pre>')
        elif kind == 'table':
            head, rows, cap, num = b[1], b[2], b[3], b[4]
            cls = lambda c: ' class="n"' if c in num else ''
            th = ''.join(f'<th scope="col"{cls(c)}>{x(h)}</th>' for c, h in enumerate(head))
            tr = ''.join('<tr>' + ''.join(f'<td{cls(c)}>{x(v)}</td>' for c, v in enumerate(r)) + '</tr>' for r in rows)
            tcls = ' class="narrow"' if len(head) <= 2 else ''
            out.append(f'<figure class="ar-fig"><table{tcls}><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table><figcaption>{x(cap)}</figcaption></figure>')
        elif kind == 'ul':
            out.append('<ul class="ar-list">' + ''.join(f'<li>{x(s)}</li>' for s in b[1]) + '</ul>')
        elif kind == 'box':
            _, bid, title, paras, (label, target) = b
            toc.append((bid, title))
            ps = ''.join(f'<p>{x(s)}</p>' for s in paras)
            out.append(f'<aside class="ar-box" aria-labelledby="{i(bid)}"><span class="tag">{U["box_tag"]}</span><h2 id="{i(bid)}">{x(title)}</h2>{ps}'
                       f'<a class="btn btn-action" href="{mod(target)}">{t(label)} →</a></aside>')
    toc.append(('faq', L['faq_h2']))
    faq = ''.join(f'<details><summary>{x(q)}</summary><p>{x(a)}</p></details>' for q, a in L['faq'])
    tocl = ''.join(f'<li><a href="#{i(a)}">{x(b)}</a></li>' for a, b in toc)
    mins = max(1, round(words(L) / 200))
    meta = f'{E(ARTS[key]["shown"][lang])} · {E(U["read"](mins))}'

    return f'''<header class="bar"><div class="wrap top"><a class="brand" href="{home}"{hm} aria-label="Summit RMS, {E(U["home"])}">{MARK_H}<b>Summit</b><span>RMS</span></a>
<nav class="nav"><span class="links">{nav}</span><a class="btn btn-gold" href="#{i("contact")}"><span class="l">{t(H["nav_cta"])}</span><span class="s">{t(H["nav_cta_short"])}</span></a>{sw}{mob}</nav></div></header>
<div class="hero mp">
<div class="wrap"><div class="ar-hero">
<nav class="mp-crumb rv" aria-label="{E(U["crumb"])}"><a href="{home}"{hm}>{t(U["home"])}</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">{t(U["article"])}</span></nav>
<div class="eyebrow rv" style="--d:120ms">{t(L["eyebrow"])}</div>
<h1 class="rv" style="--d:220ms">{x(L["h1"])}</h1>
<p class="lead rv" style="--d:420ms">{x(L["lead"])}</p>
<p class="ar-meta rv" style="--d:520ms">{meta}</p>
</div></div></div>
<main>
<section class="ar-main"><div class="wrap ar-grid">
<details class="ar-toc"><summary>{t(L["toc"])}</summary><nav aria-label="{E(U["toc_label"])}"><ol>{tocl}</ol></nav></details>
<article class="ar-body">
{"".join(out)}
<div class="ar-faq mp-faq"><h2 id="{i("faq")}">{x(L["faq_h2"])}</h2>{faq}</div>
</article>
</div></section>
<section class="contact" id="{i("contact")}" style="padding-block:0"><div class="wrap">
<div><div class="eyebrow">{t(H["k_eyebrow"])}</div><h2>{x(L["cta_h2"])}</h2><p>{x(L["cta_p"])}</p></div>
<div class="mail"><span>{t(H["k_label"])}</span><a class="addr" href="mailto:{H["email"]}">{H["email"]}</a>
<div class="row"><button class="btn btn-gold copy" type="button" data-email="{H["email"]}" data-done="{E(H["copied"])}">{t(H["copy"])}</button></div></div>
</div></section>
</main>
<footer><div class="wrap"><span>{t(H["foot"])}</span><span>© 2026 Apex Reliability · {t(H["nocookie"])}</span></div></footer>'''


def ld(key, lang):
    A = load(key); L = getattr(A, lang.upper())
    url = SITE + ('articles/' if lang == 'fr' else 'en/articles/') + L['slug'] + '/'
    art = {"@context": "https://schema.org", "@type": "Article", "headline": L['h1'], "description": L['meta_desc'],
           "inLanguage": lang, "mainEntityOfPage": url, "datePublished": ARTS[key]['date'],
           "image": SITE + ('og-fr.png' if lang == 'fr' else 'og-en.png'),
           "author": {"@type": "Organization", "name": "Summit RMS", "url": SITE},
           "publisher": {"@type": "Organization", "name": "Apex Reliability", "url": SITE}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L['faq']]}
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    return f'<script type="application/ld+json">{dump(art)}</script>\n<script type="application/ld+json">{dump(faq)}</script>'


def page(key, lang, preview=False, analytics=False):
    A = load(key); L = getattr(A, lang.upper())
    lk = links(key, lang, preview)
    fr_url = SITE + 'articles/' + A.FR['slug'] + '/'
    en_url = SITE + 'en/articles/' + A.EN['slug'] + '/'
    self_url = fr_url if lang == 'fr' else en_url
    fonts = FONTS if preview else self_fonts(lk['fonts'])
    og = SITE + ('og-fr.png' if lang == 'fr' else 'og-en.png')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(L["meta_title"])}</title>
<meta name="description" content="{E(L["meta_desc"])}">
<link rel="canonical" href="{self_url}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{fr_url}">
<meta property="og:title" content="{E(L["h1"])}">
<meta property="og:description" content="{E(L["meta_desc"])}">
<meta property="og:url" content="{self_url}">
<meta property="og:type" content="article">
<meta property="article:published_time" content="{ARTS[key]["date"]}">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#EAF2F4" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0B2730" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}">
{fonts}
<style>{CSS}{MP_CSS}{AR_CSS}</style>
{ld(key, lang)}
{ANALYTICS if analytics and not preview else ''}
</head>
<body>
{markup(key, lang, preview)}
<script>{COPY_JS}{MENU_JS}{AR_JS}</script>
</body>
</html>
'''


PV_CSS = """
.pv{position:fixed;z-index:50;left:50%;transform:translateX(-50%);bottom:calc(16px + env(safe-area-inset-bottom, 0px));display:flex;align-items:center;gap:4px;padding:5px;border-radius:999px;background:var(--surface);border:1px solid var(--line);box-shadow:0 10px 30px -10px rgba(0,0,0,.35);font-family:var(--sans)}
.pv button{border:0;background:transparent;color:var(--fg);font:600 14px/1 var(--sans);padding:10px 14px;border-radius:999px;cursor:pointer}
.pv button[aria-pressed="true"]{background:var(--action);color:var(--on-action)}
.pv .sep{width:1px;align-self:stretch;background:var(--line);margin:6px 3px}
"""
PV_JS = r"""
(function(){
  var b=[].slice.call(document.querySelectorAll('.pv [data-l]')),t=[].slice.call(document.querySelectorAll('.pv [data-t]'));
  function lang(l){document.querySelectorAll('[data-lang]').forEach(function(d){d.hidden=d.getAttribute('data-lang')!==l});
    b.forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-l')===l)});scrollTo(0,0)}
  function theme(v){document.documentElement.setAttribute('data-theme',v);t.forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-t')===v)})}
  b.forEach(function(x){x.addEventListener('click',function(){lang(x.getAttribute('data-l'))})});
  t.forEach(function(x){x.addEventListener('click',function(){theme(x.getAttribute('data-t'))})});
  document.querySelectorAll('a[href="#"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault()})});
  theme(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
})();
"""


def preview(key):
    A = load(key)
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Aperçu article · {E(A.FR["h1"])}</title>
<meta name="claude:search" content="Review preview of a draft website article for Summit RMS, in French and English. It explains how to size a minimum spare parts stock from failure modes, MTBF, supplier lead time and criticality, with formulas, tables and an FAQ. A toolbar switches language and light or dark theme, like a blog post preview.">
{FONTS}
<style>{CSS}{MP_CSS}{AR_CSS}{PV_CSS}</style></head>
<body>
<div data-lang="fr" lang="fr">{markup(key, 'fr', True, 'fr-')}</div>
<div data-lang="en" lang="en" hidden>{markup(key, 'en', True, 'en-')}</div>
<div class="pv" role="toolbar" aria-label="Aperçu"><button type="button" data-l="fr" aria-pressed="true">FR</button><button type="button" data-l="en" aria-pressed="false">EN</button>
<span class="sep"></span><button type="button" data-t="light" aria-pressed="false">Clair</button><button type="button" data-t="dark" aria-pressed="false">Sombre</button></div>
<script>{COPY_JS}{MENU_JS}{AR_JS}{PV_JS}</script>
</body></html>
'''


def build(out, keys):
    www = os.path.join(out, 'www')
    fonts_src = os.path.join(os.path.dirname(sys.modules['common'].__file__), '..', 'fonts')
    if os.path.isdir(fonts_src):
        shutil.copytree(fonts_src, os.path.join(www, 'fonts'), dirs_exist_ok=True)
    for k in keys:
        A = load(k)
        for lang in ('fr', 'en'):
            L = getattr(A, lang.upper())
            d = os.path.join(www, 'articles' if lang == 'fr' else os.path.join('en', 'articles'), L['slug'])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(k, lang, analytics=True))
        open(os.path.join(out, 'article-preview.html'), 'w', encoding='utf-8').write(preview(k))
        print(k, 'fr', words(A.FR), 'words;', 'en', words(A.EN), 'words')
        print('  sitemap:', SITE + 'articles/' + A.FR['slug'] + '/', SITE + 'en/articles/' + A.EN['slug'] + '/')


if __name__ == '__main__':
    build(sys.argv[1], list(ARTS))
