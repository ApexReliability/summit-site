# -*- coding: utf-8 -*-
"""Module 02 · AMDEC dynamique / Dynamic FMECA. Reference module page: other modules copy this shape.

Product rule: the FMECA rating never changes by itself. Summit RMS compares each mode's
real MTBF with its rated MTBF, flags the gaps, and lists the flagged modes in a dedicated window.
The engineer decides whether to revise the rating.

Required in FR and EN (same keys):
  meta_title, meta_desc, h1_a, h1_em, h1_b, lead,
  pains_h2, pains [(title, text) x3],
  steps_h2, steps [(title, text) x3 or x4],
  detail_h2, detail_p, detail_points [(bold lead-in, rest of sentence) x3],
  feats_h2, feats [(tag, title, text) x6],
  data_h2, data_p, data [(name, description, 'imp'|'inp'|'calc')],
  flow_in (module key or 'cmms', text), flow_self (text), flow_out (module key or 'cmms', text),
  faq [(question, answer) x3 to x5], cta_h2, cta_p,
  mock (strings used by hero_mock and detail_visual).
Also: CSS (every rule scoped under .m-<key>), hero_mock(L, t), detail_visual(L, t).
t() escapes text and applies French typography; always pass visible text through it.
"""
FR = dict(
 meta_title="AMDEC dynamique · Summit RMS",
 meta_desc="Une AMDEC confrontée à vos ordres de travail : MTBF réel par mode de défaillance, écarts avec la cotation signalés et réunis dans une fenêtre dédiée. Démo sur demande.",
 h1_a="Une AMDEC ", h1_em="vérifiée", h1_b=" par chaque panne réelle.",
 lead="Chaque panne rattachée à un mode de défaillance donne le MTBF réel de ce mode. Summit RMS le compare à la cotation de votre AMDEC et signale les écarts : vous savez quels modes revoir, sur des faits.",
 pains_h2="Une AMDEC est juste le jour de l'atelier. Ensuite, elle dérive.",
 pains=[
  ("Une cotation figée", "Les occurrences sont estimées en atelier, à dire d'expert. Personne ne les reprend quand les pannes réelles s'accumulent."),
  ("Un fichier à part", "L'AMDEC vit dans un tableur, loin des ordres de travail. La relier à l'historique demande des soirées de recoupement."),
  ("Des écarts invisibles", "Un mode coté rare qui casse tous les trimestres ne se voit nulle part. Le risque réel est sous-estimé, et le plan de maintenance avec."),
 ],
 steps_h2="De l'atelier AMDEC à une analyse qui reste juste",
 steps=[
  ("Reprenez votre AMDEC", "Importez vos analyses existantes ou construisez-les dans l'outil, équipement par équipement, avec votre grille de cotation."),
  ("Rattachez les pannes", "Dans la revue des ordres de travail, chaque panne est reliée à un mode de défaillance. L'historique se range sous le bon mode."),
  ("Comparez au réel", "Le MTBF mesuré de chaque mode est comparé au MTBF saisi dans l'AMDEC. Un écart d'un facteur 2 ou plus, dans un sens ou dans l'autre, est signalé."),
  ("Décidez depuis le mode", "Révisez la cotation si les faits le justifient, créez une action ou ajustez le plan de maintenance, sans quitter le mode concerné."),
 ],
 detail_h2="Les modes qui s'écartent de l'AMDEC, réunis dans une seule fenêtre",
 detail_p="Une fenêtre dédiée liste les modes dont le MTBF réel s'écarte de la cotation, avec l'écart et le nombre de pannes. Vous voyez d'un coup d'œil quelles lignes de l'AMDEC revoir.",
 detail_points=[
  ("La cotation reste la vôtre :", "l'AMDEC garde les valeurs de l'atelier. Summit RMS signale l'écart, et c'est vous qui décidez de réviser."),
  ("Petits échantillons :", "un MTBF mesuré sur moins de 3 pannes est affiché en retrait, et un filtre le masque de la fenêtre des écarts."),
  ("Risque résiduel :", "chaque action porte sa cotation révisée. Le risque résiduel de l'analyse, en classe A, B ou C, se lit sur l'évaluation actuelle et baisse à mesure que les actions se finalisent."),
 ],
 feats_h2="Ce que vous faites avec l'AMDEC dynamique",
 feats=[
  ("Reprise", "Vos AMDEC existantes", "Reprenez vos analyses actuelles plutôt que de repartir de zéro. La structure d'équipements sert de squelette."),
  ("Paramétrage", "Votre grille de cotation", "Échelles de gravité, d'occurrence et de détection réglées avec vous, avec des échelons d'occurrence exprimés en MTBF."),
  ("Historique", "MTBF réel par mode", "Le MTBF mesuré de chaque mode de défaillance, calculé sur les pannes qui lui sont rattachées."),
  ("Écarts", "Une fenêtre des écarts", "Les modes dont le MTBF mesuré s'écarte d'un facteur 2 du MTBF saisi, dans un sens ou dans l'autre, sont signalés et réunis dans une fenêtre dédiée."),
  ("Actions", "Actions liées au mode", "Chaque action, qu'il s'agisse d'un plan préventif, d'une modification ou d'une pièce de rechange, est rattachée au mode qu'elle traite."),
  ("Traçabilité", "Versions suivies", "Les versions de gammes et les changements de statut des actions sont datés : vous savez ce qui était en place, et depuis quand."),
 ],
 data_h2="Peu de données pour démarrer",
 data_p="L'AMDEC dynamique part de ce que vous avez déjà. Ce qui manque dans votre GMAO se saisit directement dans l'outil.",
 data=[
  ("Structure d'équipements", "Sites, lignes, équipements et composants", 'imp'),
  ("AMDEC existantes", "Modes de défaillance, causes, effets et cotations", 'imp'),
  ("Grille de cotation", "Échelles de gravité, d'occurrence et de détection", 'inp'),
  ("Pannes rattachées", "Date de détection, durée d'arrêt, équipement et mode de défaillance", 'imp'),
  ("MTBF réel par mode", "Calculé à partir des pannes rattachées", 'calc'),
 ],
 flow_in=('revue', "Les pannes de vos ordres de travail, chacune rattachée à un mode de défaillance."),
 flow_self="Le MTBF réel de chaque mode, comparé à sa cotation, et les écarts signalés.",
 flow_out=('actions', "Les modes à revoir, à traiter depuis l'AMDEC par une action ou un plan."),
 faq=[
  ("Faut-il refaire nos AMDEC ?", "Non. Vos analyses existantes sont reprises lors de l'intégration, et la structure d'équipements de votre GMAO sert de base. Vous les complétez ensuite au fil de l'eau."),
  ("La cotation change-t-elle toute seule ?", "Non. Summit RMS calcule le MTBF réel de chaque mode et signale les écarts avec la cotation dans une fenêtre dédiée. La cotation reste celle de votre AMDEC tant que vous ne la révisez pas. Pour un mode, vous pouvez aussi choisir explicitement de retenir le MTBF mesuré à la place du MTBF saisi."),
  ("Et les pannes sans mode de défaillance ?", "Elles restent dans la file de revue des ordres de travail jusqu'à ce qu'un mode leur soit attribué. D'ici là, elles ne comptent dans le MTBF d'aucun mode."),
  ("AMDEC moyens ou AMDEC produit ?", "Summit RMS traite l'AMDEC moyens : les modes de défaillance de vos équipements. L'AMDEC produit, menée en conception, n'est pas son objet."),
 ],
 read=[("Lire l'article : mettre à jour son AMDEC maintenance à partir des ordres de travail", 'mettre-a-jour-amdec-maintenance')],
 cta_h2="Voyez quels modes s'écartent de votre AMDEC",
 cta_p="En 30 minutes, nous vous montrons l'AMDEC dynamique sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
 mock=dict(
  title="AMDEC · Pompe P-104", tag="Données d'exemple",
  cols=("Mode de défaillance", "G", "O", "D", "C", "Écart"),
  cols_full=("Mode de défaillance", "Gravité", "Occurrence", "Détection", "Criticité", "Écart entre MTBF mesuré et saisi"),
  rows=[("Usure roulement", 4, 2, 3, 24, "× 4"), ("Fuite garniture", 3, 3, 2, 18, ""), ("Désalignement", 3, 2, 3, 18, ""), ("Cavitation", 4, 1, 4, 16, "")],
  tl_label="Pannes rattachées · Usure roulement", tl_span="24 mois",
  chip="Écart × 4", alert="MTBF mesuré 6 mois, saisi 24 mois",
  aria="Exemple d'AMDEC de la pompe P-104 : l'usure roulement, saisie avec un MTBF de 24 mois, casse en moyenne tous les 6 mois. L'écart d'un facteur 4 est signalé sur la ligne, la cotation reste inchangée.",
  gx_title="Modes en écart", gx_sub="MTBF mesuré à un facteur 2 ou plus du MTBF saisi",
  gx_cols=("Mode · équipement", "Saisi", "Mesuré", "Écart"),
  gx_rows=[("Usure roulement", "Pompe P-104 · 4 pannes", "24 mois", "6 mois", "× 4", "up"),
           ("Colmatage filtre", "Compresseur K-2 · 5 pannes", "12 mois", "5 mois", "× 2,4", "up"),
           ("Déchirure bande", "Convoyeur C-12 · 3 pannes", "24 mois", "10 mois", "× 2,4", "up"),
           ("Fuite vérin", "Presse PR-7 · 3 pannes", "12 mois", "28 mois", "× 2,3", "down")],
  gx_up="Casse plus souvent que prévu", gx_down="Casse moins souvent que prévu",
  gx_aria="Fenêtre des modes en écart : quatre modes dont le MTBF mesuré s'écarte d'un facteur 2 ou plus du MTBF saisi dans l'AMDEC. L'usure roulement de la pompe P-104 est en tête avec un écart d'un facteur 4.",
  gx_foot="La cotation de l'AMDEC ne change pas : vous décidez de la réviser depuis le mode.",
 ),
)

EN = dict(
 meta_title="Dynamic FMECA · Summit RMS",
 meta_desc="An FMECA checked against your work orders: real MTBF per failure mode, gaps with the rating flagged and gathered in a dedicated window. Demo on request.",
 h1_a="An FMECA ", h1_em="checked", h1_b=" against every real failure.",
 lead="Every failure linked to a failure mode gives that mode's real MTBF. Summit RMS compares it with your FMECA rating and flags the gaps: you know which modes to revisit, on facts.",
 pains_h2="An FMECA is right on the day of the workshop. Then it drifts.",
 pains=[
  ("A frozen rating", "Occurrence is estimated in a workshop, on expert judgement. Nobody revisits it as real failures pile up."),
  ("A separate file", "The FMECA lives in a spreadsheet, far from the work orders. Linking it to history takes evenings of cross-checking."),
  ("Gaps nobody sees", "A mode rated as rare that fails every quarter shows up nowhere. The real risk is underestimated, and so is the maintenance plan."),
 ],
 steps_h2="From the FMECA workshop to an analysis that stays right",
 steps=[
  ("Bring in your FMECA", "Import your existing analyses or build them in the software, asset by asset, with your own rating scale."),
  ("Link the failures", "In work order review, each failure is tied to a failure mode. History files itself under the right mode."),
  ("Compare with reality", "Each mode's measured MTBF is compared with the MTBF entered in the FMECA. A gap of 2× or more, either way, is flagged."),
  ("Decide from the mode", "Revise the rating if the facts call for it, create an action or adjust the maintenance plan, without leaving the mode in question."),
 ],
 detail_h2="The modes that drift from the FMECA, gathered in one window",
 detail_p="A dedicated window lists the modes whose real MTBF is off their rating, with the gap and the number of failures. You see at a glance which FMECA lines to revisit.",
 detail_points=[
  ("The rating stays yours:", "the FMECA keeps the workshop values. Summit RMS flags the gap, and you decide whether to revise."),
  ("Small samples:", "an MTBF measured on fewer than 3 failures is shown dimmed, and a filter hides it from the window of gaps."),
  ("Residual risk:", "each action carries its revised rating. The analysis's residual risk, as class A, B or C, is read from the current assessment and drops as actions are completed."),
 ],
 feats_h2="What you do with the dynamic FMECA",
 feats=[
  ("Migration", "Your existing FMECAs", "Bring in your current analyses instead of starting from scratch. Your asset structure is the backbone."),
  ("Settings", "Your rating scale", "Severity, occurrence and detection scales set up with you, with occurrence levels expressed as MTBF."),
  ("History", "Real MTBF per mode", "The measured MTBF of each failure mode, calculated from the failures linked to it."),
  ("Gaps", "A window of gaps", "Modes whose measured MTBF is 2× off the entered MTBF, either way, are flagged and gathered in a dedicated window."),
  ("Actions", "Actions tied to the mode", "Every action, whether a preventive plan, a modification or a spare part, is tied to the mode it addresses."),
  ("Traceability", "Versions tracked", "Routine versions and action status changes are dated: you know what was in place, and since when."),
 ],
 data_h2="Little data to get started",
 data_p="The dynamic FMECA starts from what you already have. Whatever your CMMS lacks is entered directly in the software.",
 data=[
  ("Asset structure", "Sites, lines, assets and components", 'imp'),
  ("Existing FMECAs", "Failure modes, causes, effects and ratings", 'imp'),
  ("Rating scale", "Severity, occurrence and detection scales", 'inp'),
  ("Linked failures", "Detection date, downtime, asset and failure mode", 'imp'),
  ("Real MTBF per mode", "Calculated from the linked failures", 'calc'),
 ],
 flow_in=('revue', "The failures in your work orders, each linked to a failure mode."),
 flow_self="Each mode's real MTBF, compared with its rating, and the gaps flagged.",
 flow_out=('actions', "The modes to revisit, dealt with from the FMECA through an action or a plan."),
 faq=[
  ("Do we have to redo our FMECAs?", "No. Your existing analyses are brought in during integration, with your CMMS asset structure as the base. You then complete them as you go."),
  ("Does the rating change by itself?", "No. Summit RMS calculates each mode's real MTBF and flags gaps with the rating in a dedicated window. The rating stays the one in your FMECA until you revise it. For a given mode, you can also choose explicitly to use the measured MTBF instead of the entered one."),
  ("What about failures with no failure mode?", "They stay in the work order review queue until a mode is assigned. Until then, they count towards no mode's MTBF."),
  ("Process FMECA or design FMECA?", "Summit RMS handles FMECA on your equipment: the failure modes of your assets. Design FMECA, carried out on a product, is not what it is for."),
 ],
 read=[("Read the article: how to keep your maintenance FMECA up to date", 'keep-maintenance-fmeca-up-to-date')],
 cta_h2="See which modes drift from your FMECA",
 cta_p="In 30 minutes, we show you the dynamic FMECA on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
 mock=dict(
  title="FMECA · Pump P-104", tag="Sample data",
  cols=("Failure mode", "S", "O", "D", "C", "Gap"),
  cols_full=("Failure mode", "Severity", "Occurrence", "Detection", "Criticality", "Gap between measured and entered MTBF"),
  rows=[("Bearing wear", 4, 2, 3, 24, "× 4"), ("Seal leak", 3, 3, 2, 18, ""), ("Misalignment", 3, 2, 3, 18, ""), ("Cavitation", 4, 1, 4, 16, "")],
  tl_label="Linked failures · Bearing wear", tl_span="24 months",
  chip="Gap × 4", alert="Measured MTBF 6 months, entered 24 months",
  aria="Sample FMECA for pump P-104: bearing wear, entered with an MTBF of 24 months, fails every 6 months on average. The 4× gap is flagged on the line and the rating stays unchanged.",
  gx_title="Modes off their rating", gx_sub="Measured MTBF 2× or more off the entered MTBF",
  gx_cols=("Mode · asset", "Entered", "Measured", "Gap"),
  gx_rows=[("Bearing wear", "Pump P-104 · 4 failures", "24 mo", "6 mo", "× 4", "up"),
           ("Filter clogging", "Compressor K-2 · 5 failures", "12 mo", "5 mo", "× 2.4", "up"),
           ("Belt tear", "Conveyor C-12 · 3 failures", "24 mo", "10 mo", "× 2.4", "up"),
           ("Cylinder leak", "Press PR-7 · 3 failures", "12 mo", "28 mo", "× 2.3", "down")],
  gx_up="Fails more often than rated", gx_down="Fails less often than rated",
  gx_aria="Window of modes off their rating: four modes whose measured MTBF is 2× or more off the MTBF entered in the FMECA. Bearing wear on pump P-104 comes first with a 4× gap.",
  gx_foot="The FMECA rating does not change: you decide whether to revise it from the mode.",
 ),
)

CSS = r"""
/* module 02: FMECA table with a gap flag (hero) and the window of modes off their rating (detail) */
.m-amdec .fm{font-size:14px}
.m-amdec .fm-row{display:grid;grid-template-columns:minmax(0,1fr) 1.9em 1.9em 1.9em 2.4em 3.6em;gap:6px;align-items:center;padding:9px 10px;border-radius:8px}
.m-amdec .fm-row>span:not(:first-child){text-align:center;font-family:var(--mono);font-variant-numeric:tabular-nums}
.m-amdec .fm-head{font-family:var(--mono);font-size:11.5px;letter-spacing:.06em;color:var(--muted);padding-block:0 6px}
.m-amdec .fm-head abbr{text-decoration:none}
.m-amdec .fm-row.hot{background:var(--raised)}
.m-amdec .fm-n{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.m-amdec .fm-flag{display:inline-block;background:var(--gold);color:var(--on-gold);border-radius:5px;padding:0 6px;font-weight:600;white-space:nowrap}
.m-amdec .fm-none{color:var(--muted)}
.m-amdec .fm-tl{margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}
.m-amdec .fm-tl-h{display:flex;justify-content:space-between;gap:12px;font-size:13px;color:var(--muted)}
.m-amdec .fm-tl-h span:last-child{font-family:var(--mono);font-size:12px;white-space:nowrap}
.m-amdec .fm-axis{position:relative;height:24px;margin:8px 6px 0}
.m-amdec .fm-axis::before{content:"";position:absolute;left:0;right:0;top:50%;height:2px;margin-top:-1px;border-radius:1px;background:var(--raised)}
.m-amdec .fm-axis i{position:absolute;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--action);box-shadow:0 0 0 3px var(--surface)}
.m-amdec .fm-axis i:last-child{background:var(--gold)}
.m-amdec .fm-alert{display:flex;align-items:center;flex-wrap:wrap;gap:10px;margin-top:14px;background:var(--raised);border-radius:8px;padding:10px 12px;font-size:14px}

.m-amdec .gx-sub{font-size:13.5px;color:var(--muted);margin:-8px 0 14px}
.m-amdec .gx-row{display:grid;grid-template-columns:minmax(0,1fr) 5.8em 4.4em 3.6em;gap:10px;align-items:center;padding:11px 12px;border-radius:9px}
.m-amdec .gx-row+.gx-row{border-top:1px solid var(--line)}
.m-amdec .gx-row.hot{background:var(--raised);border-top-color:transparent}
.m-amdec .gx-row.hot+.gx-row{border-top-color:transparent}
.m-amdec .gx-head{font-family:var(--mono);font-size:11.5px;letter-spacing:.06em;color:var(--muted);padding-block:0 8px}
.m-amdec .gx-row>span:not(:first-child){font-family:var(--mono);font-size:13px;font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.m-amdec .gx-m{display:flex;align-items:flex-start;gap:9px;min-width:0}
.m-amdec .gx-m b{display:block;font-size:14.5px;font-weight:600;line-height:1.3}
.m-amdec .gx-m small{display:block;font-size:12.5px;color:var(--muted);line-height:1.35;margin-top:2px}
.m-amdec .gx-dir{flex:none;width:20px;height:20px;margin-top:1px;border-radius:5px;display:grid;place-items:center}
.m-amdec .gx-dir svg{width:12px;height:12px}
.m-amdec .gx-dir.up{background:var(--gold);color:var(--on-gold)}
.m-amdec .gx-dir.down{border:1.5px solid var(--fg2);color:var(--fg2)}
.m-amdec .gx-gap{display:inline-block;border-radius:5px;padding:1px 6px;font-weight:600}
.m-amdec .gx-row .gx-gap.up{background:var(--gold);color:var(--on-gold)}
.m-amdec .gx-row .gx-gap.down{background:var(--raised);color:var(--fg)}
.m-amdec .gx-row.hot .gx-gap.down{background:var(--surface)}
.m-amdec .gx-leg{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:14px;font-size:13px;color:var(--muted)}
.m-amdec .gx-leg span{display:inline-flex;align-items:center;gap:7px}
.m-amdec .gx-leg .gx-dir{width:16px;height:16px;margin:0}
.m-amdec .gx-leg .gx-dir svg{width:10px;height:10px}
.m-amdec .gx-foot{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-family:var(--mono);font-size:12.5px;color:var(--fg2)}
@media (prefers-reduced-motion: no-preference){
  .m-amdec .fm-axis i{animation:pop .4s cubic-bezier(.3,1.6,.5,1) both;animation-delay:var(--d,0ms)}
  .m-amdec .fm-flag{animation:snap .45s 1.6s cubic-bezier(.3,1.6,.5,1) both}
  .io-focus .m-amdec .mp-detail.in .gx-row:not(.gx-head){animation:rise .5s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
}
@media (max-width:640px){
  .m-amdec .fm{font-size:13.5px}
  .m-amdec .fm-row{grid-template-columns:minmax(0,1fr) 1.5em 1.5em 1.5em 2.1em 3.3em;gap:4px;padding:8px}
  .m-amdec .gx-row{grid-template-columns:minmax(0,1fr) 4.9em 3.3em 3.3em;gap:6px;padding:10px 8px}
  .m-amdec .gx-row>span:not(:first-child){font-size:12px}
  .m-amdec .gx-dir{display:none}
  .m-amdec .gx-leg .gx-dir{display:grid}
}
"""

ARROW = {'up': '<svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M6 10V2M2.5 5.5 6 2l3.5 3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
         'down': '<svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M6 2v8M2.5 6.5 6 10l3.5-3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'}


def hero_mock(L, t):
    m = L['mock']
    head = ''.join(
        f'<span>{t(c)}</span>' if n == 0 else f'<span><abbr title="{t(m["cols_full"][n])}">{t(c)}</abbr></span>'
        for n, c in enumerate(m['cols']))
    rows = ''.join(
        f'<div class="fm-row{" hot" if r[5] else ""}"><span class="fm-n">{t(r[0])}</span>'
        + ''.join(f'<span>{v}</span>' for v in r[1:5])
        + (f'<span><span class="fm-flag">{t(r[5])}</span></span>' if r[5] else '<span class="fm-none">·</span>')
        + '</div>'
        for r in m['rows'])
    dots = ''.join(f'<i style="left:{x}%;--d:{1100 + k * 140}ms"></i>' for k, x in enumerate((9, 35, 62, 90)))
    return f'''<div class="mock" role="img" aria-label="{t(m["aria"])}"><div class="mock-h"><b>{t(m["title"])}</b><span>{t(m["tag"])}</span></div>
<div class="fm"><div class="fm-row fm-head">{head}</div>{rows}</div>
<div class="fm-tl"><div class="fm-tl-h"><span>{t(m["tl_label"])}</span><span>{t(m["tl_span"])}</span></div><div class="fm-axis">{dots}</div></div>
<div class="fm-alert"><span class="chip">{t(m["chip"])}</span><span>{t(m["alert"])}</span></div></div>'''


def detail_visual(L, t):
    m = L['mock']
    head = '<div class="gx-row gx-head">' + ''.join(f'<span>{t(c)}</span>' for c in m['gx_cols']) + '</div>'
    rows = ''.join(
        f'<div class="gx-row{" hot" if k == 0 else ""}" style="--d:{150 + k * 110}ms"><span class="gx-m"><span class="gx-dir {d}" title="{t(m["gx_" + d])}">{ARROW[d]}</span>'
        f'<span><b>{t(a)}</b><small>{t(b)}</small></span></span><span>{t(c)}</span><span>{t(r)}</span><span><span class="gx-gap {d}">{t(g)}</span></span></div>'
        for k, (a, b, c, r, g, d) in enumerate(m['gx_rows']))
    return f'''<div class="mp-vis-h"><b>{t(m["gx_title"])}</b><span>{t(m["tag"])}</span></div>
<p class="gx-sub">{t(m["gx_sub"])}</p>
<div class="gx" role="img" aria-label="{t(m["gx_aria"])}">{head}{rows}</div>
<div class="gx-leg" aria-hidden="true"><span><span class="gx-dir up">{ARROW["up"]}</span>{t(m["gx_up"])}</span><span><span class="gx-dir down">{ARROW["down"]}</span>{t(m["gx_down"])}</span></div>
<div class="gx-foot">{t(m["gx_foot"])}</div>'''
