# -*- coding: utf-8 -*-
"""In-depth module pages (MKT-11): one page per Summit RMS module, in French and English,
with the same identity, light/dark themes, focus effect and mobile layout as the home page.

Build all:        python3 modpages.py OUT
Build one module: python3 modpages.py OUT --only amdec
Output:
  OUT/www/                      site root as it would go online (fonts + module pages, relative links)
  OUT/www/modules/<slug>/       French pages
  OUT/www/en/modules/<slug>/    English pages
  OUT/modules-preview.html      single-file preview (module picker, FR/EN, desktop/mobile, light/dark)

Each module's content lives in mods/m_<key>.py. mods/m_amdec.py is the reference: copy its shape.
"""
import os, sys, json, importlib, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import CSS, MARK_H, ARR, FOCUS_JS, COPY_JS, MENU_JS, FONTS, FAV, ANALYTICS, menus, self_fonts, T, E
from content import FR as HOME_FR, EN as HOME_EN
import articles

SITE = 'https://summit-reliability.fr/'
ORDER = ['revue', 'amdec', 'actions', 'kpi', 'priorisation']
# names and tags match the feature cards on the home page, so a link from a card lands on a page with the same name
REG = {
 'revue':        dict(num=1, slug=dict(fr='revue-des-ordres-de-travail', en='work-order-review'),
                      name=dict(fr="Revue des ordres de travail", en="Work order review"),
                      short=dict(fr="Revue des OT", en="Work order review"),
                      tag=dict(fr="OT → mode de défaillance", en="WO → failure mode")),
 'amdec':        dict(num=2, slug=dict(fr='amdec-dynamique', en='dynamic-fmeca'),
                      name=dict(fr="AMDEC dynamique", en="Dynamic FMECA"),
                      short=dict(fr="AMDEC dynamique", en="Dynamic FMECA"),
                      tag=dict(fr="Gravité × Occurrence × Détection", en="Severity × Occurrence × Detection")),
 'actions':      dict(num=3, slug=dict(fr='plan-de-maintenance-et-stocks', en='maintenance-plan-and-spares'),
                      name=dict(fr="Actions depuis l'AMDEC", en="Actions from the FMECA"),
                      short=dict(fr="Actions depuis l'AMDEC", en="Actions from the FMECA"),
                      tag=dict(fr="Plan préventif · Stock minimum", en="Preventive plan · Minimum stock")),
 'kpi':          dict(num=4, slug=dict(fr='indicateurs-mtbf-mttr', en='mtbf-mttr-indicators'),
                      name=dict(fr="Indicateurs de fiabilité", en="Reliability indicators"),
                      short=dict(fr="Indicateurs de fiabilité", en="Reliability indicators"),
                      tag=dict(fr="MTBF · MTTR", en="MTBF · MTTR")),
 'priorisation': dict(num=5, slug=dict(fr='priorisation-des-equipements', en='asset-prioritization'),
                      name=dict(fr="Vue de priorisation", en="Prioritization view"),
                      short=dict(fr="Vue de priorisation", en="Prioritization view"),
                      tag=dict(fr="Criticité × Historique × Couverture", en="Criticality × History × Coverage")),
}

UI = {
 'fr': dict(home="Accueil", rail="Les modules de Summit RMS", crumb="Fil d'Ariane", module="Module",
            pains="Le constat", how="Comment ça marche", detail="En détail", feats="Fonctions",
            data="Données utilisées", data_list="Données utilisées par ce module", loop="Dans la boucle",
            loop_h2="Ce que ce module reçoit, et ce qu'il transmet",
            loop_p="Les cinq modules se suivent : chacun reprend ce que le précédent a produit. Vous pouvez commencer par celui qui répond à votre besoin.",
            from_="Reçoit de", to_="Transmet à", this="Ce module", cmms="GMAO", cmms_name="Votre GMAO",
            faq="Questions fréquentes", faq_h2="Vos questions sur ce module",
            cta_demo="Demander une démo", cta_how="Voir comment ça marche",
            src=dict(imp="Import ou saisie", inp="Saisi dans Summit RMS", calc="Calculé"),
            manual="Chaque donnée a sa saisie manuelle dans Summit RMS. Si votre GMAO ne la contient pas, ou si son accès ne la fournit pas, vous la renseignez directement : l'import ne fait que pré-remplir.",
            sample="Données d'exemple"),
 'en': dict(home="Home", rail="Summit RMS modules", crumb="Breadcrumb", module="Module",
            pains="The problem", how="How it works", detail="In detail", feats="Features",
            data="Data used", data_list="Data used by this module", loop="In the loop",
            loop_h2="What this module takes in, and what it passes on",
            loop_p="The five modules follow one another: each one builds on what the previous one produced. You can start with whichever meets your need.",
            from_="Takes in from", to_="Passes on to", this="This module", cmms="CMMS", cmms_name="Your CMMS",
            faq="FAQ", faq_h2="Your questions about this module",
            cta_demo="Book a demo", cta_how="See how it works",
            src=dict(imp="Import or manual entry", inp="Entered in Summit RMS", calc="Calculated"),
            manual="Every data item has its own manual entry in Summit RMS. If your CMMS doesn't hold it, or its access doesn't provide it, you enter it directly: an import only pre-fills.",
            sample="Sample data"),
}

INFO = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="M12 11v6M12 7.5v.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'

MP_CSS = r"""
/* ---------- module pages: same hero band and sections as the home page, plus a module rail, numbered steps, a detail visual, data list, loop and FAQ ---------- */
:root{--r1:#E6EFF1;--r2:#C7DCE0;--r3:#FBE3A0;--r4:#F6CB4D;--on-r:#00303A}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--r1:#12333D;--r2:#1B4752;--r3:#4A4115;--r4:#7A6210;--on-r:#E8F1F3}}
:root[data-theme="dark"]{--r1:#12333D;--r2:#1B4752;--r3:#4A4115;--r4:#7A6210;--on-r:#E8F1F3}
.mp-rail{border-bottom:1px solid var(--hero-line)}
.mp-rail ol{list-style:none;margin:0;padding:0;display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.mp-rail ol::-webkit-scrollbar{display:none}
.mp-rail li{flex:1 0 auto}
.mp-rail a{display:flex;align-items:baseline;gap:9px;padding:13px 12px 12px;text-decoration:none;color:var(--on-hero-2);font-size:14.5px;white-space:nowrap;border-bottom:3px solid transparent}
.mp-rail a b{font-family:var(--mono);font-weight:500;font-size:12px;letter-spacing:.06em}
.mp-rail a:hover{color:var(--on-hero)}
.mp-rail a[aria-current]{color:var(--on-hero);font-weight:600;border-bottom-color:var(--gold)}
.hero-grid.mp-hero{padding-block:40px 84px}
.mp-hero h1{font-size:clamp(1.95rem,3.7vw,3.05rem)}
.mp-crumb{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:14px;color:var(--on-hero-2)}
.mp-crumb a{color:var(--on-hero-2);text-decoration:none}
.mp-crumb a:hover{color:var(--on-hero);text-decoration:underline}
.mp-crumb [aria-current]{color:var(--on-hero)}
.mp-crumb .sep{opacity:.5}
.mp-hero .eyebrow{margin-top:22px}

.mp-steps{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(var(--n,4),minmax(0,1fr));gap:24px;counter-reset:st}
.mp-steps li{counter-increment:st;position:relative;padding-top:18px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:8px}
.mp-steps li::before{content:counter(st,decimal-leading-zero);font-family:var(--mono);font-size:14px;color:var(--fg2);letter-spacing:.06em}
.mp-steps li::after{content:"";position:absolute;top:-2px;left:0;width:40px;height:3px;border-radius:2px;background:var(--gold)}
.mp-steps h3{font-size:1.12rem}
.mp-steps p{color:var(--muted);font-size:16px}

.mp-detail{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:56px;align-items:center}
.mp-detail .txt{display:flex;flex-direction:column;gap:16px}
.mp-detail h2{font-size:clamp(1.6rem,2.8vw,2.25rem)}
.mp-detail .txt > p{color:var(--muted);font-size:1.06rem}
.mp-points{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-direction:column;gap:14px}
.mp-points li{position:relative;padding-left:24px;color:var(--muted);font-size:16px}
.mp-points li::before{content:"";position:absolute;left:0;top:.6em;width:10px;height:10px;border-radius:2px;background:var(--gold)}
.mp-points b{color:var(--fg);font-weight:600}
.mp-vis{background:var(--surface);color:var(--fg);border:1px solid var(--line);border-radius:14px;padding:24px;box-shadow:var(--mock-shadow)}
.mp-vis-h{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:18px}
.mp-vis-h b{font-size:16px}
.mp-vis-h b{min-width:0}
.mp-vis-h span{flex:none;white-space:nowrap;font-family:var(--mono);font-size:12px;color:var(--muted)}

.mp-split{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:56px;align-items:start}
.mp-data{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:12px;background:var(--surface);overflow:hidden}
.mp-data li{display:flex;justify-content:space-between;align-items:center;gap:8px 18px;padding:15px 18px;border-top:1px solid var(--line)}
.mp-data li:first-child{border-top:0}
.mp-data .d{min-width:0}
.mp-data .d b{display:block;font-weight:600;font-size:16px}
.mp-data .d span{display:block;color:var(--muted);font-size:14.5px;line-height:1.45;margin-top:2px}
.src{flex:none;font-family:var(--mono);font-size:12px;border-radius:6px;padding:3px 9px;white-space:nowrap}
.src.imp{background:var(--raised);color:var(--fg2)}
.src.inp{border:1px dashed var(--line);color:var(--muted)}
.src.calc{background:var(--action);color:var(--on-action)}
.mp-read a{color:var(--fg2);font-weight:600;text-underline-offset:3px}
.mp-read a:hover{color:var(--fg)}
.mp-note{margin-top:16px;display:flex;gap:12px;align-items:flex-start;border-left:3px solid var(--gold);background:var(--raised);border-radius:0 10px 10px 0;padding:14px 16px;font-size:15px;line-height:1.5}
.mp-note svg{flex:none;width:20px;height:20px;color:var(--fg2);margin-top:1px}

.mp-flow{display:flex;gap:10px;align-items:stretch;margin-top:40px}
.mp-flow .node{flex:1 1 0;min-width:0;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:var(--fg)}
.mp-flow .node .where{align-self:flex-start;font-family:var(--mono);font-size:12px;letter-spacing:.08em;color:var(--fg2);background:var(--raised);border-radius:5px;padding:2px 8px}
.mp-flow .node.cmms .where{color:var(--muted);background:transparent;border:1px dashed var(--line)}
.mp-flow .node b{font-size:1.06rem;line-height:1.3}
.mp-flow .node p{font-size:15px;color:var(--muted);line-height:1.5}
.mp-flow .node.cur{background:var(--band);border-color:var(--band);color:var(--on-band)}
.mp-flow .node.cur .where{background:var(--gold);color:var(--on-gold)}
.mp-flow .node.cur p{color:var(--on-band-2)}
.mp-flow .node .go{margin-top:auto;padding-top:6px;font-size:14px;font-weight:600;color:var(--fg2)}

.mp-faq details{border-top:1px solid var(--line)}
.mp-faq details:last-child{border-bottom:1px solid var(--line)}
.mp-faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:18px;align-items:center;padding:18px 0;font-weight:600;font-size:1.05rem;line-height:1.4}
.mp-faq summary::-webkit-details-marker{display:none}
.mp-faq summary::after{content:"";flex:none;width:10px;height:10px;margin-right:7px;border-right:2px solid var(--fg2);border-bottom:2px solid var(--fg2);transform:translateY(-3px) rotate(45deg);transition:transform .2s ease}
.mp-faq details[open] summary::after{transform:translateY(2px) rotate(-135deg)}
.mp-faq details p{padding:0 0 20px;color:var(--muted);max-width:64ch}
.mp-faq summary:hover{color:var(--fg2)}

@media (hover:hover) and (prefers-reduced-motion: no-preference){
  .mp-flow a.node{transition:border-color .2s ease,transform .2s ease}
  .mp-flow a.node:hover{border-color:var(--fg2);transform:translateY(-2px)}
}
@media (max-width:980px){.mp-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:900px){.mp-detail,.mp-split{grid-template-columns:minmax(0,1fr);gap:32px}.mp-detail .mp-vis{order:2}}
@media (max-width:860px){.mp-flow{flex-direction:column}.mp-flow .arr{transform:rotate(90deg)}
  .mp-rail ol{-webkit-mask-image:linear-gradient(90deg,#000 82%,transparent);mask-image:linear-gradient(90deg,#000 82%,transparent)}}
@media (max-width:640px){
  .hero-grid.mp-hero{padding-block:24px 56px}
  .mp-steps{grid-template-columns:minmax(0,1fr);gap:22px;margin-top:32px}
  .mp-vis{padding:16px}
  .mp-data li{flex-wrap:wrap}
  .mp-flow{margin-top:28px}
}
"""

RAIL_JS = """
(function(){var a=document.querySelector('.mp-rail [aria-current]');if(a){var o=a.closest('ol');if(o.scrollWidth>o.clientWidth)o.scrollLeft+=a.getBoundingClientRect().left-o.getBoundingClientRect().left-4}})();
"""
# inside the preview, links between pages are handled by the preview toolbar
PREVIEW_JS = """
document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;
  var m=a.getAttribute('data-mod'),g=a.getAttribute('data-go-lang'),h=a.hasAttribute('data-home');
  if(m||g||h){e.preventDefault();var msg={mp:1,mod:m,lang:g,home:h};if(window.mpGo)window.mpGo(msg);else parent.postMessage(msg,'*')}});
"""


def load(key):
    return importlib.import_module('mods.m_' + key)


def available():
    return [k for k in ORDER if os.path.exists(os.path.join(HERE, 'mods', 'm_%s.py' % k))]


def links(key, lang, preview):
    """Relative links, so the pages work on the live site and opened from disk."""
    root = '../../' if lang == 'fr' else '../../../'
    home = root if lang == 'fr' else root + 'en/'
    def mod(k, lg=lang):
        return root + ('modules/' if lg == 'fr' else 'en/modules/') + REG[k]['slug'][lg] + '/'
    other = 'en' if lang == 'fr' else 'fr'
    if preview:
        return dict(root=root, home='#', mod=lambda k, lg=lang: '#', other='#', fonts=None)
    return dict(root=root, home=home, mod=mod, other=mod(key, other), fonts=root + 'fonts/')


def markup(key, lang, preview=False, p=''):
    """Body of one module page. p prefixes ids, so several pages can sit in one preview document."""
    M = load(key); L = getattr(M, lang.upper()); R = REG[key]; U = UI[lang]
    H = HOME_FR if lang == 'fr' else HOME_EN
    # quotes escaped too, so the same text is safe inside aria-label and title attributes
    t = lambda s: T({'lang': lang}, s).replace('"', '&quot;')
    lk = links(key, lang, preview)
    home, mod = lk['home'], lk['mod']
    other = 'en' if lang == 'fr' else 'fr'
    i = lambda n: p + n
    hm = ' data-home' if preview else ''
    sw = f'<a class="lang" href="{lk["other"]}" data-go-lang="{other}" hreflang="{other}" lang="{other}" title="{E(H["switch_title"])}">{H["switch_label"]}</a>'
    items = [(REG[k]['num'], REG[k]['name'][lang], H['mods_blurb'][n], mod(k), f' data-mod="{k}"' + (' aria-current="page"' if k == key else ''))
             for n, k in enumerate(ORDER)]
    dd, art_dd, mob = menus(t, H, items, (f'{home}#fonctionnalites', hm),
                            [(f'{home}#concept', H['nav'][0], hm), (f'{home}#offre', H['nav'][2], hm)], i,
                            articles.for_menu(lang, home, preview=preview))
    nav = f'<a href="{home}#concept"{hm}>{t(H["nav"][0])}</a>{dd}<a href="{home}#offre"{hm}>{t(H["nav"][2])}</a>{art_dd}'
    cur = ' aria-current="page"'
    rail = ''.join(
        f'<li><a href="{mod(k)}" data-mod="{k}"{cur if k == key else ""}><b>{REG[k]["num"]:02d}</b>{t(REG[k]["short"][lang])}</a></li>'
        for k in ORDER)
    pains = ''.join(f'<div class="constat"><h3>{t(a)}</h3><p>{t(b)}</p></div>' for a, b in L['pains'])
    steps = ''.join(f'<li><h3>{t(a)}</h3><p>{t(b)}</p></li>' for a, b in L['steps'])
    points = ''.join(f'<li><b>{t(a)}</b> {t(b)}</li>' for a, b in L['detail_points'])
    feats = ''.join(f'<div class="feat"><span class="tag">{t(a)}</span><h3>{t(b)}</h3><p>{t(c)}</p></div>' for a, b, c in L['feats'])
    data = ''.join(f'<li><div class="d"><b>{t(a)}</b><span>{t(b)}</span></div><span class="src {s}">{t(U["src"][s])}</span></li>' for a, b, s in L['data'])

    def node(k, txt, label):
        if k == 'cmms':
            return f'<div class="node cmms"><span class="where">{t(label)} · {t(U["cmms"])}</span><b>{t(U["cmms_name"])}</b><p>{t(txt)}</p></div>'
        return (f'<a class="node" href="{mod(k)}" data-mod="{k}"><span class="where">{t(label)} · {REG[k]["num"]:02d}</span>'
                f'<b>{t(REG[k]["name"][lang])}</b><p>{t(txt)}</p><span class="go" aria-hidden="true">{t(REG[k]["name"][lang])} →</span></a>')
    fk_in, f_in = L['flow_in']; fk_out, f_out = L['flow_out']
    flow = (node(fk_in, f_in, U['from_']) + ARR +
            f'<div class="node cur" aria-current="page"><span class="where">{t(U["this"])} · {R["num"]:02d}</span><b>{t(R["name"][lang])}</b><p>{t(L["flow_self"])}</p></div>' +
            ARR + node(fk_out, f_out, U['to_']))
    faq = ''.join(f'<details><summary>{t(q)}</summary><p>{t(a)}</p></details>' for q, a in L['faq'])
    art = lambda slug: '#' if preview else lk['root'] + ('articles/' if lang == 'fr' else 'en/articles/') + slug + '/'
    reads = ''.join(f'<p class="mp-read"><a href="{art(slug)}">{t(label)} →</a></p>' for label, slug in L.get('read', []))

    return f'''<header class="bar"><div class="wrap top"><a class="brand" href="{home}"{hm} aria-label="Summit RMS, {E(U["home"])}">{MARK_H}<b>Summit</b><span>RMS</span></a>
<nav class="nav"><span class="links">{nav}</span><a class="btn btn-gold" href="#{i("contact")}"><span class="l">{t(H["nav_cta"])}</span><span class="s">{t(H["nav_cta_short"])}</span></a>{sw}{mob}</nav></div></header>
<div class="hero mp m-{key}">
<nav class="mp-rail" aria-label="{E(U["rail"])}"><div class="wrap"><ol>{rail}</ol></div></nav>
<div class="wrap"><div class="hero-grid mp-hero focus" id="{i("top")}"><div>
<nav class="mp-crumb rv" aria-label="{E(U["crumb"])}"><a href="{home}"{hm}>{t(U["home"])}</a><span class="sep" aria-hidden="true">/</span><a href="{home}#fonctionnalites"{hm}>{t(H["nav"][1])}</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">{t(R["name"][lang])}</span></nav>
<div class="eyebrow rv" style="--d:120ms">{t(U["module"])} {R["num"]:02d} · {t(R["tag"][lang])}</div>
<h1 style="--d:220ms">{t(L["h1_a"])}<em>{t(L["h1_em"])}</em>{t(L["h1_b"])}</h1>
<p class="lead rv" style="--d:480ms">{t(L["lead"])}</p>
<div class="ctas rv" style="--d:620ms"><a class="btn btn-gold" href="#{i("contact")}">{t(U["cta_demo"])}</a><a class="btn btn-ghost" href="#{i("comment")}">{t(U["cta_how"])}</a></div>
</div>
{M.hero_mock(L, t)}
</div></div></div>
<main class="m-{key}">
<section id="{i("constat")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(U["pains"])}</div><h2>{t(L["pains_h2"])}</h2></div>
<div class="constats">{pains}</div></div></section>
<section class="alt" id="{i("comment")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(U["how"])}</div><h2>{t(L["steps_h2"])}</h2></div>
<ol class="mp-steps" style="--n:{len(L["steps"])}">{steps}</ol></div></section>
<section id="{i("detail")}"><div class="wrap mp-detail focus">
<div class="mp-vis">{M.detail_visual(L, t)}</div>
<div class="txt"><div class="eyebrow">{t(U["detail"])}</div><h2>{t(L["detail_h2"])}</h2><p>{t(L["detail_p"])}</p><ul class="mp-points">{points}</ul></div>
</div></section>
<section class="alt" id="{i("fonctions")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(U["feats"])}</div><h2>{t(L["feats_h2"])}</h2></div>
<div class="features">{feats}</div></div></section>
<section id="{i("donnees")}"><div class="wrap mp-split focus">
<div class="sec-head"><div class="eyebrow">{t(U["data"])}</div><h2>{t(L["data_h2"])}</h2><p>{t(L["data_p"])}</p></div>
<div><ul class="mp-data" aria-label="{E(U["data_list"])}">{data}</ul><p class="mp-note">{INFO}<span>{t(U["manual"])}</span></p></div>
</div></section>
<section class="alt" id="{i("boucle")}"><div class="wrap focus">
<div class="sec-head"><div class="eyebrow">{t(U["loop"])}</div><h2>{t(U["loop_h2"])}</h2><p>{t(U["loop_p"])}</p></div>
<div class="mp-flow">{flow}</div></div></section>
<section id="{i("faq")}"><div class="wrap mp-split focus">
<div class="sec-head"><div class="eyebrow">{t(U["faq"])}</div><h2>{t(U["faq_h2"])}</h2>{reads}</div>
<div class="mp-faq">{faq}</div></div></section>
<section class="contact" id="{i("contact")}" style="padding-block:0"><div class="wrap focus">
<div><div class="eyebrow">{t(H["k_eyebrow"])}</div><h2>{t(L["cta_h2"])}</h2><p>{t(L["cta_p"])}</p></div>
<div class="mail"><span>{t(H["k_label"])}</span><a class="addr" href="mailto:{H["email"]}">{H["email"]}</a>
<div class="row"><button class="btn btn-gold copy" type="button" data-email="{H["email"]}" data-done="{E(H["copied"])}">{t(H["copy"])}</button></div></div>
</div></section>
</main>
<footer><div class="wrap"><span>{t(H["foot"])}</span><span>© 2026 Apex Reliability · {t(H["nocookie"])}</span></div></footer>'''


def module_css(keys):
    return ''.join(load(k).CSS for k in keys)


def page(key, lang, preview=False, analytics=False):
    M = load(key); L = getattr(M, lang.upper()); R = REG[key]
    lk = links(key, lang, preview)
    self_url = SITE + ('modules/' if lang == 'fr' else 'en/modules/') + R['slug'][lang] + '/'
    fr_url = SITE + 'modules/' + R['slug']['fr'] + '/'
    en_url = SITE + 'en/modules/' + R['slug']['en'] + '/'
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
<meta property="og:title" content="{E(L["meta_title"])}">
<meta property="og:description" content="{E(L["meta_desc"])}">
<meta property="og:url" content="{self_url}">
<meta property="og:type" content="website">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#EAF2F4" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0B2730" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{FAV}">
{fonts}
<style>{CSS}{MP_CSS}{M.CSS}</style>
{ANALYTICS if analytics and not preview else ''}
</head>
<body>
{markup(key, lang, preview)}
<script>{COPY_JS}{FOCUS_JS}{MENU_JS}{RAIL_JS}{PREVIEW_JS if preview else ""}</script>
</body>
</html>
'''


PV_CSS = """
.pv{position:fixed;z-index:50;left:50%;transform:translateX(-50%);bottom:calc(16px + env(safe-area-inset-bottom, 0px));display:flex;align-items:center;gap:4px;padding:5px;border-radius:999px;background:var(--surface);border:1px solid var(--line);box-shadow:0 10px 30px -10px rgba(0,0,0,.35);font-family:var(--sans);max-width:calc(100vw - 24px)}
.pv button{border:0;background:transparent;color:var(--fg);font:600 14px/1 var(--sans);padding:10px 14px;border-radius:999px;cursor:pointer}
.pv button[aria-pressed="true"]{background:var(--action);color:var(--on-action)}
.pv select{appearance:none;-webkit-appearance:none;border:1px solid var(--line);background:var(--bg);color:var(--fg);font:600 14px/1 var(--sans);padding:10px 30px 10px 14px;border-radius:999px;cursor:pointer;max-width:15em;background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:calc(100% - 17px) 55%,calc(100% - 12px) 55%;background-size:5px 5px;background-repeat:no-repeat}
.pv .sep{width:1px;align-self:stretch;background:var(--line);margin:6px 3px}
@media (max-width:760px){.pv .dev,.pv .sep.d{display:none}.pv button{padding:10px 11px}.pv select{max-width:9.5em}}
.phone-view{min-height:100vh;background:var(--raised);display:flex;flex-direction:column;align-items:center;gap:16px;padding-block:32px 110px;padding-left:max(16px, env(safe-area-inset-left, 0px));padding-right:max(16px, env(safe-area-inset-right, 0px))}
.phone-view p{margin:0;font-family:var(--mono);font-size:13px;color:var(--muted);text-align:center}
.phone{width:412px;max-width:100%;height:min(844px, calc(100vh - 170px));min-height:560px;border-radius:46px;border:11px solid #0B1A1F;background:#0B1A1F;box-shadow:0 30px 70px -30px rgba(0,0,0,.5);overflow:hidden}
.phone iframe{width:100%;height:100%;border:0;border-radius:35px;display:block;background:#F3F7F8}
"""


def preview(keys):
    blocks, frames = [], {}
    for k in keys:
        frames[k] = {}
        for lg in ('fr', 'en'):
            blocks.append(f'<div data-pg="{k}-{lg}" lang="{lg}" hidden>{markup(k, lg, preview=True, p=k + "-" + lg + "-")}</div>')
            frames[k][lg] = page(k, lg, preview=True)
    opts = ''.join(f'<option value="{k}">{REG[k]["num"]:02d} · {E(REG[k]["short"]["fr"])}</option>' for k in keys)
    data = json.dumps(frames, ensure_ascii=False).replace('</', '<\\/')
    return f'''<title>Summit module pages</title>
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS}
<style>{CSS}{MP_CSS}{module_css(keys)}{PV_CSS}</style>
<div id="pv-desktop">{''.join(blocks)}</div>
<div id="pv-mobile" class="phone-view" hidden><div class="phone"><iframe id="pv-frame" title="Mobile preview"></iframe></div><p>390 px · vue mobile / mobile view</p></div>
<div class="pv" role="toolbar" aria-label="Preview">
<select id="pv-mod" aria-label="Module">{opts}</select>
<span class="sep"></span>
<button type="button" data-pv-lang="fr" aria-pressed="true">FR</button><button type="button" data-pv-lang="en" aria-pressed="false">EN</button>
<span class="sep d"></span>
<button type="button" class="dev" data-pv-dev="desktop" aria-pressed="true">Desktop</button><button type="button" class="dev" data-pv-dev="mobile" aria-pressed="false">Mobile</button>
<span class="sep"></span>
<button type="button" data-pv-theme="light" aria-pressed="false">Light</button><button type="button" data-pv-theme="dark" aria-pressed="false">Dark</button>
</div>
<script>
var PAGES={data};
var st={{mod:{json.dumps(keys[0])},lang:'fr',dev:'desktop'}};
function press(a,v){{document.querySelectorAll('['+a+']').forEach(function(b){{b.setAttribute('aria-pressed',String(b.getAttribute(a)===v))}})}}
function theme(){{return document.documentElement.getAttribute('data-theme')}}
function applyFrameTheme(f){{var t=theme();if(t)try{{f.contentDocument.documentElement.setAttribute('data-theme',t)}}catch(e){{}}}}
function render(){{
  var id=st.mod+'-'+st.lang;
  document.querySelectorAll('[data-pg]').forEach(function(d){{d.hidden=d.getAttribute('data-pg')!==id}});
  document.documentElement.lang=st.lang;
  document.getElementById('pv-desktop').hidden=st.dev!=='desktop';
  document.getElementById('pv-mobile').hidden=st.dev!=='mobile';
  if(st.dev==='mobile'){{var f=document.getElementById('pv-frame');if(f.getAttribute('data-id')!==id){{f.setAttribute('data-id',id);f.srcdoc=PAGES[st.mod][st.lang]}}}}
  document.getElementById('pv-mod').value=st.mod;press('data-pv-lang',st.lang);press('data-pv-dev',st.dev);
  var a=document.querySelector('[data-pg="'+id+'"] .mp-rail [aria-current]');if(a){{var o=a.closest('ol');o.scrollLeft=0;if(o.scrollWidth>o.clientWidth)o.scrollLeft=a.getBoundingClientRect().left-o.getBoundingClientRect().left-4}}
  window.dispatchEvent(new Event('resize'));
}}
function go(m){{var top=false;if(m.mod&&PAGES[m.mod]){{st.mod=m.mod;top=true}}if(m.lang){{st.lang=m.lang;top=true}}render();if(top)window.scrollTo(0,0)}}
window.mpGo=go;
window.addEventListener('message',function(e){{if(e.data&&e.data.mp)go(e.data)}});
document.getElementById('pv-mod').addEventListener('change',function(){{go({{mod:this.value}})}});
document.querySelectorAll('[data-pv-lang]').forEach(function(b){{b.addEventListener('click',function(){{go({{lang:b.getAttribute('data-pv-lang')}})}})}});
document.querySelectorAll('[data-pv-dev]').forEach(function(b){{b.addEventListener('click',function(){{st.dev=b.getAttribute('data-pv-dev');render();window.scrollTo(0,0)}})}});
document.querySelectorAll('[data-pv-theme]').forEach(function(b){{b.addEventListener('click',function(){{var t=b.getAttribute('data-pv-theme');document.documentElement.setAttribute('data-theme',t);applyFrameTheme(document.getElementById('pv-frame'));press('data-pv-theme',t)}})}});
document.getElementById('pv-frame').addEventListener('load',function(){{applyFrameTheme(this)}});
press('data-pv-theme',matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
render();
{COPY_JS}{FOCUS_JS}{MENU_JS}{PREVIEW_JS}
</script>
'''


def build(out, keys):
    www = os.path.join(out, 'www')
    os.makedirs(www, exist_ok=True)
    if not os.path.isdir(os.path.join(www, 'fonts')):
        shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(www, 'fonts'))
    for k in keys:
        for lg in ('fr', 'en'):
            d = os.path.join(www, 'modules' if lg == 'fr' else 'en/modules', REG[k]['slug'][lg])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w').write(page(k, lg))
    name = 'modules-preview.html' if len(keys) > 1 else 'modules-preview-%s.html' % keys[0]
    open(os.path.join(out, name), 'w').write(preview(keys))
    return [os.path.join(www, 'modules', REG[k]['slug']['fr'], 'index.html') for k in keys]


if __name__ == '__main__':
    out = sys.argv[1]
    keys = [sys.argv[sys.argv.index('--only') + 1]] if '--only' in sys.argv else available()
    for p in build(out, keys):
        print(p)
