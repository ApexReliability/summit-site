# -*- coding: utf-8 -*-
"""Module 04 · Indicateurs de fiabilité / Reliability indicators (MTBF, MTTR). Same shape as mods/m_amdec.py.

Hero mock: a small reliability dashboard for one line (MTBF and MTTR tiles for the selected asset, then a list of
assets with their failures, MTBF and MTTR; Presse PR-7 is flagged: fewer than 3 failures, MTBF not representative).
Detail visual: MTBF per failure mode for Pompe P-104, each mode placed on the FMECA occurrence scale expressed as
MTBF bands, with its rated band highlighted (a range chart, distinct from the FMECA table and matrix of module 02).
"""
FR = dict(
 meta_title="Indicateurs de fiabilité MTBF et MTTR · Summit RMS",
 meta_desc="Le MTBF et le MTTR de chaque équipement, et le MTBF de chaque mode de défaillance comparé à l'AMDEC, calculés sur les pannes rattachées. Sans retraitement dans Excel. Démo sur demande.",
 h1_a="Le MTBF de chaque équipement, ", h1_em="mode par mode", h1_b=".",
 lead="Le MTBF et le MTTR de chaque équipement, calculés sur l'historique de vos ordres de travail. L'ingénieur et son responsable lisent les mêmes chiffres, sans retraitement dans Excel, jusqu'au mode de défaillance.",
 pains_h2="Un MTBF global dit qu'un équipement casse. Jamais pourquoi.",
 pains=[
  ("Un chiffre sans cause", "Beaucoup de GMAO affichent un MTBF global, ou classent les équipements par coût d'intervention. Aucun des deux ne dit quel mode de défaillance revient."),
  ("Des soirées dans Excel", "Pour un MTBF par équipement, l'ingénieur exporte les ordres de travail, trie les pannes à la main et recalcule. Le mois suivant, tout est à refaire."),
  ("Des moyennes trompeuses", "Un MTBF calculé sur deux pannes a l'air aussi solide qu'un autre. Et une année sans panne donne un MTBF indéfini, au moment où l'on voudrait lire un progrès."),
 ],
 steps_h2="Des pannes rattachées aux indicateurs, sans tableur",
 steps=[
  ("Rattachez les pannes", "En revue des ordres de travail, chaque panne porte sa date de détection, sa durée d'arrêt, son équipement et son mode de défaillance. Ce que la GMAO fournit est pré-rempli, le reste se saisit à la main."),
  ("Lisez par équipement", "Le MTBF se calcule sur les pannes de l'équipement, temps d'arrêt déduit. Le MTTR, sur la durée de ses ordres de travail correctifs, même réalisés sans arrêt de production. Une panne saisie sur un composant compte pour l'équipement parent."),
  ("Mesurez par mode", "Le MTBF est aussi mesuré par mode de défaillance. Vous voyez quel mode fait tomber l'équipement en panne le plus souvent."),
  ("Comparez à l'AMDEC", "Le MTBF mesuré de chaque mode est comparé au MTBF saisi dans l'AMDEC. Un écart d'un facteur 2, dans un sens ou dans l'autre, est signalé et le mode entre dans la liste de revue."),
 ],
 detail_h2="Le mode qui casse trop tôt sort de sa plage",
 detail_p="Dans l'AMDEC, chaque échelon d'occurrence correspond à une plage de MTBF, par exemple de 24 à 60 mois. Le MTBF mesuré de chaque mode se compare donc directement à sa cotation.",
 detail_points=[
  ("Écart signalé :", "quand le MTBF mesuré s'écarte d'un facteur 2 ou plus du MTBF saisi dans l'AMDEC, dans un sens ou dans l'autre, l'écart est signalé et le mode rejoint la liste de revue."),
  ("Moins de 3 pannes :", "le MTBF est affiché en retrait, avec son nombre de pannes, et la liste de revue peut masquer ces modes."),
  ("Sur des causes renseignées :", "le MTBF d'un mode se calcule sur les pannes que l'ingénieur a rattachées à ce mode en revue des ordres de travail."),
 ],
 feats_h2="Ce que vous faites avec les indicateurs de fiabilité",
 feats=[
  ("Tableau de bord", "MTBF et MTTR par équipement", "Les deux indicateurs de chaque équipement, pour l'ingénieur comme pour son responsable. Vous choisissez le niveau de l'arbre, puis tout le parc, une branche ou un groupe d'équipements."),
  ("Arborescence", "Composants comptés au parent", "Une panne saisie sur un composant compte pour l'équipement dont il fait partie. Rien ne se perd entre les niveaux."),
  ("Par mode", "MTBF par mode de défaillance", "Mesuré sur les pannes rattachées à chaque mode. Vous savez quel mode revient, pas seulement que l'équipement casse."),
  ("AMDEC", "Comparé à la cotation", "Le MTBF mesuré de chaque mode est comparé à son échelon d'occurrence, exprimé en plage de MTBF. Un écart d'un facteur 2 envoie le mode en liste de revue."),
  ("Représentativité", "Seuil de 3 pannes", "Un MTBF mesuré sur moins de 3 pannes reste visible, en retrait, et peut être masqué de la liste de revue."),
  ("Peu de pannes", "Pannes par an", "Quand les pannes sont rares, le nombre de pannes par an se lit mieux que le MTBF. La fiche d'un plan affiche ainsi « 4 → 0 par an » sur les modes qu'il couvre, et juge son efficacité d'abord sur cette baisse."),
 ],
 data_h2="Des indicateurs tirés de vos pannes",
 data_p="Les chiffres se calculent sur l'historique de vos ordres de travail, et le MTBF d'un mode sur les pannes rattachées à ce mode. Ce que votre GMAO ne fournit pas se saisit directement dans l'outil.",
 data=[
  ("Pannes rattachées", "Date de détection, durée d'arrêt, équipement et mode de défaillance", 'imp'),
  ("Structure d'équipements", "Équipements et composants, pour compter chaque panne sur l'équipement parent", 'imp'),
  ("Occurrence cotée en AMDEC", "Échelon de chaque mode, exprimé en plage de MTBF", 'imp'),
  ("MTBF et MTTR par équipement", "MTBF sur les pannes, MTTR sur les ordres de travail correctifs", 'calc'),
  ("MTBF par mode et écarts", "Calculés sur les pannes de chaque mode, comparés au MTBF saisi dans l'AMDEC", 'calc'),
 ],
 flow_in=('revue', "Les pannes de vos ordres de travail, avec leur durée d'arrêt et leur mode de défaillance."),
 flow_self="Le MTBF et le MTTR de chaque équipement, et le MTBF de chaque mode comparé à l'AMDEC.",
 flow_out=('priorisation', "L'historique de pannes de chaque équipement, qui pèse dans son score de priorité."),
 faq=[
  ("Quelle différence avec le MTBF de notre GMAO ?", "Beaucoup de GMAO affichent déjà un MTBF global ou un classement par coût d'intervention. Summit RMS relie le MTBF aux modes de défaillance et le compare à l'AMDEC, à partir de pannes dont la cause a été renseignée."),
  ("Que vaut un MTBF calculé sur peu de pannes ?", "Le MTBF d'un équipement est toujours donné avec son nombre de pannes. Celui d'un mode de défaillance, mesuré sur moins de 3 pannes, est affiché en retrait. Avec peu de pannes, le nombre de pannes par an se lit mieux : 4 pannes une année puis 0 la suivante donnent un MTBF indéfini, mais se lisent simplement 4 → 0."),
  ("Les pannes d'un composant comptent-elles pour l'équipement ?", "Oui. Une panne saisie sur un composant compte pour son équipement parent dans l'arborescence. Le MTBF de l'équipement tient donc compte de ses composants."),
  ("Faut-il connecter notre GMAO pour démarrer ?", "Non. Chaque champ d'une panne, de la date de détection au mode de défaillance, peut venir de la GMAO ou être saisi à la main. Un import ne fait que pré-remplir."),
 ],
 read=[("Lire l'article : le calcul du MTBF et du MTTR, avec un exemple chiffré", 'calcul-mtbf-mttr')],
 cta_h2="Voyez le MTBF de chaque mode face à l'AMDEC",
 cta_p="En 30 minutes, nous vous montrons les indicateurs de fiabilité sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
 mock=dict(
  title="Fiabilité · Ligne 2", tag="Données d'exemple",
  sel="Pompe P-104 · 9 pannes",
  tiles=[("MTBF", "3,7", "mois", "temps moyen entre pannes"), ("MTTR", "4,2", "h", "temps moyen de réparation")],
  cols=("Équipement", "Pannes", "MTBF", "MTTR"), units=("", "", "mois", "h"),
  rows=[("Pompe P-104", "9", "3,7", "4,2"), ("Compresseur K-2", "6", "5,5", "6,8"), ("Convoyeur C-12", "4", "8,9", "1,5"), ("Presse PR-7", "2", "17", "2,1")],
  nr="MTBF moyen établi sur 4 équipements, pour 21 pannes au total",
  aria="Exemple de tableau de bord de fiabilité pour la ligne 2. Pompe P-104 : MTBF de 3,7 mois et MTTR de 4,2 heures, sur 9 pannes. Compresseur K-2 : MTBF 5,5 mois, MTTR 6,8 heures. Convoyeur C-12 : MTBF 8,9 mois, MTTR 1,5 heure. Presse PR-7 : MTBF 17 mois sur 2 pannes. Le MTBF moyen est établi sur 4 équipements et 21 pannes.",
  dv_title="MTBF par mode · Pompe P-104",
  dv_lv="Échelon d'occurrence coté en AMDEC", dv_ax="MTBF, en mois",
  ticks=("6", "12", "24", "60"),
  # (mode, meta, measured MTBF position in % of the scale or None, rated band 0..4 from "< 6 months" to "> 60 months", state, badge)
  modes=[
   ("Usure roulement", "4 pannes · 6 mois", 20, 3, 'gap', "Écart × 4"),
   ("Fuite garniture", "3 pannes · 14 mois", 44.4, 2, 'ok', "Dans la plage"),
   ("Désalignement", "2 pannes · 30 mois", 64.9, 3, 'few', "Moins de 3 pannes"),
   ("Cavitation", "Aucune panne", None, 4, 'none', "MTBF indisponible"),
  ],
  leg=("Plage cotée en AMDEC", "MTBF mesuré", "Écart signalé", "Moins de 3 pannes"),
  foot="Écart signalé dès un facteur 2 · Usure roulement → liste de revue",
  dv_aria="MTBF mesuré par mode de défaillance pour la pompe P-104, placé sur l'échelle d'occurrence de l'AMDEC exprimée en plages de MTBF. Usure roulement : 6 mois sur 4 pannes, pour une plage cotée de 24 à 60 mois ; écart d'un facteur 4 signalé. Fuite garniture : 14 mois sur 3 pannes, dans sa plage de 12 à 24 mois. Désalignement : 30 mois sur 2 pannes, moins de 3 pannes, non représentatif. Cavitation : aucune panne, plage cotée au-delà de 60 mois.",
 ),
)

EN = dict(
 meta_title="MTBF and MTTR reliability indicators · Summit RMS",
 meta_desc="MTBF and MTTR for each asset, and each failure mode's MTBF compared with the FMECA, calculated from linked failures. No reworking in Excel. Demo on request.",
 h1_a="MTBF for every asset, ", h1_em="mode by mode", h1_b=".",
 lead="MTBF and MTTR for each asset, calculated from your work order history. Engineers and their managers read the same figures, with no reworking in Excel, right down to the failure mode.",
 pains_h2="A global MTBF tells you an asset fails. Never why.",
 pains=[
  ("A figure with no cause", "Many CMMS show a global MTBF, or rank assets by intervention cost. Neither tells you which failure mode keeps coming back."),
  ("Evenings in Excel", "To get an MTBF per asset, the engineer exports work orders, sorts out the failures by hand and recalculates. Next month, it all starts again."),
  ("Misleading averages", "An MTBF calculated on two failures looks as solid as any other. And a year with no failures gives an undefined MTBF, just when you want to see progress."),
 ],
 steps_h2="From linked failures to indicators, with no spreadsheet",
 steps=[
  ("Link the failures", "In work order review, each failure carries its detection date, downtime, asset and failure mode. Whatever the CMMS provides is pre-filled, the rest is entered by hand."),
  ("Read by asset", "MTBF is calculated from the asset's failures, with downtime taken out. MTTR comes from the duration of its corrective work orders, including those done without stopping production. A failure logged on a component counts for its parent asset."),
  ("Measure by mode", "MTBF is also measured per failure mode. You see which mode brings the asset down most often."),
  ("Compare with the FMECA", "Each mode's measured MTBF is compared with the MTBF entered in the FMECA. A 2× gap, either way, is flagged and the mode goes into the review list."),
 ],
 detail_h2="The mode that fails too soon falls out of its band",
 detail_p="In the FMECA, each occurrence level stands for an MTBF band, for example 24 to 60 months. So each mode's measured MTBF compares directly with its rating.",
 detail_points=[
  ("Gap flagged:", "when the measured MTBF is 2× or more off the MTBF entered in the FMECA, either way, the gap is flagged and the mode joins the review list."),
  ("Fewer than 3 failures:", "the MTBF is shown dimmed, with its number of failures, and the review list can hide these modes."),
  ("Built on recorded causes:", "a mode's MTBF is calculated from the failures the engineer linked to that mode in work order review."),
 ],
 feats_h2="What you do with reliability indicators",
 feats=[
  ("Dashboard", "MTBF and MTTR per asset", "Both indicators for every asset, for engineers and their managers alike. You pick the level of the tree, then the whole fleet, one branch or a group of assets."),
  ("Asset tree", "Components count for the parent", "A failure logged on a component counts for the asset it belongs to. Nothing gets lost between levels."),
  ("Per mode", "MTBF per failure mode", "Measured from the failures linked to each mode. You know which mode keeps coming back, not just that the asset fails."),
  ("FMECA", "Compared with the rating", "Each mode's measured MTBF is compared with its occurrence level, expressed as an MTBF band. A 2× gap sends the mode to the review list."),
  ("Representativeness", "3-failure threshold", "An MTBF measured on fewer than 3 failures stays visible, dimmed, and can be hidden from the review list."),
  ("Few failures", "Failures per year", "When failures are rare, failures per year reads better than MTBF. A plan sheet shows failures per year on the modes it covers, such as 4 → 0, and judges its effectiveness on that drop first."),
 ],
 data_h2="Indicators drawn from your failures",
 data_p="The figures are calculated from your work order history, and a mode's MTBF from the failures linked to that mode. Whatever your CMMS does not provide is entered directly in the software.",
 data=[
  ("Linked failures", "Detection date, downtime, asset and failure mode", 'imp'),
  ("Asset structure", "Assets and components, so each failure counts for its parent asset", 'imp'),
  ("FMECA occurrence rating", "Each mode's level, expressed as an MTBF band", 'imp'),
  ("MTBF and MTTR per asset", "MTBF from failures, MTTR from corrective work orders", 'calc'),
  ("MTBF per mode and gaps", "Calculated from each mode's failures, compared with the MTBF entered in the FMECA", 'calc'),
 ],
 flow_in=('revue', "The failures in your work orders, with their downtime and failure mode."),
 flow_self="Each asset's MTBF and MTTR, and each mode's MTBF compared with the FMECA.",
 flow_out=('priorisation', "Each asset's failure history, which weighs in its priority score."),
 faq=[
  ("How is this different from our CMMS MTBF?", "Many CMMS already show a global MTBF or a ranking by intervention cost. Summit RMS ties MTBF to failure modes and compares it with the FMECA, using failures whose cause has been recorded."),
  ("What is an MTBF worth on few failures?", "An asset's MTBF always comes with its number of failures. A failure mode's MTBF measured on fewer than 3 failures is shown dimmed. With few failures, failures per year reads better: 4 failures one year and 0 the next give an undefined MTBF, but simply read 4 → 0."),
  ("Do component failures count for the asset?", "Yes. A failure logged on a component counts for its parent asset in the asset tree. So the asset's MTBF takes its components into account."),
  ("Do we need to connect our CMMS to get started?", "No. Every field of a failure, from detection date to failure mode, can come from the CMMS or be entered by hand. An import only pre-fills."),
 ],
 read=[("Read the article: how to calculate MTBF and MTTR, with an example", 'calculate-mtbf-mttr')],
 cta_h2="See each mode's MTBF set against the FMECA",
 cta_p="In 30 minutes, we show you the reliability indicators on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
 mock=dict(
  title="Reliability · Line 2", tag="Sample data",
  sel="Pump P-104 · 9 failures",
  tiles=[("MTBF", "3.7", "months", "mean time between failures"), ("MTTR", "4.2", "h", "mean time to repair")],
  cols=("Asset", "Failures", "MTBF", "MTTR"), units=("", "", "months", "h"),
  rows=[("Pump P-104", "9", "3.7", "4.2"), ("Compressor K-2", "6", "5.5", "6.8"), ("Conveyor C-12", "4", "8.9", "1.5"), ("Press PR-7", "2", "17", "2.1")],
  nr="Mean MTBF based on 4 assets, for 21 failures in total",
  aria="Sample reliability dashboard for line 2. Pump P-104: MTBF of 3.7 months and MTTR of 4.2 hours, over 9 failures. Compressor K-2: MTBF 5.5 months, MTTR 6.8 hours. Conveyor C-12: MTBF 8.9 months, MTTR 1.5 hours. Press PR-7: MTBF 17 months over 2 failures. The mean MTBF is based on 4 assets and 21 failures.",
  dv_title="MTBF per mode · Pump P-104",
  dv_lv="FMECA occurrence level", dv_ax="MTBF, in months",
  ticks=("6", "12", "24", "60"),
  modes=[
   ("Bearing wear", "4 failures · 6 months", 20, 3, 'gap', "Gap × 4"),
   ("Seal leak", "3 failures · 14 months", 44.4, 2, 'ok', "Within band"),
   ("Misalignment", "2 failures · 30 months", 64.9, 3, 'few', "Fewer than 3 failures"),
   ("Cavitation", "No failures", None, 4, 'none', "MTBF unavailable"),
  ],
  leg=("Band rated in the FMECA", "Measured MTBF", "Gap flagged", "Fewer than 3 failures"),
  foot="Gap flagged from 2× on · Bearing wear → review list",
  dv_aria="Measured MTBF per failure mode for pump P-104, placed on the FMECA occurrence scale expressed as MTBF bands. Bearing wear: 6 months over 4 failures, against a rated band of 24 to 60 months; a 4× gap is flagged. Seal leak: 14 months over 3 failures, within its 12 to 24 month band. Misalignment: 30 months over 2 failures, fewer than 3 failures, not representative. Cavitation: no failures, rated band above 60 months.",
 ),
)

CSS = r"""
/* module 04: reliability dashboard (hero) and MTBF per mode on the FMECA occurrence scale (detail) */
.m-kpi .kp-sel{display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--muted);margin-bottom:10px}
.m-kpi .kp-sel::before{content:"";flex:none;width:9px;height:9px;border-radius:2px;background:var(--gold)}
.m-kpi .kp-tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.m-kpi .kp-tile{position:relative;background:var(--raised);border-radius:10px;padding:12px 14px 13px;display:flex;flex-direction:column;gap:2px;min-width:0}
.m-kpi .kp-tile .k{font-family:var(--mono);font-size:12px;letter-spacing:.08em;color:var(--fg2)}
.m-kpi .kp-tile .v{font-size:32px;font-weight:600;line-height:1.15;letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:var(--fg)}
.m-kpi .kp-tile .v small{font-size:15px;font-weight:500;letter-spacing:0;margin-left:5px;color:var(--fg2)}
.m-kpi .kp-tile .d{font-size:12.5px;line-height:1.35;color:var(--muted)}
.m-kpi .kp-tb{margin-top:16px;padding-top:12px;border-top:1px solid var(--line);font-size:14px}
.m-kpi .kp-r{display:grid;grid-template-columns:minmax(0,1fr) 4.4em 3.6em 3.2em;gap:6px;align-items:center;padding:7px 10px;border-radius:8px}
.m-kpi .kp-r>span:not(:first-child){text-align:right;font-family:var(--mono);font-variant-numeric:tabular-nums}
.m-kpi .kp-r.hd{padding-block:0 4px;align-items:end}
.m-kpi .kp-r.hd>span{font-family:var(--mono);font-size:11.5px;line-height:1.3;letter-spacing:.04em;color:var(--muted)}
.m-kpi .kp-r.hd small{display:block;font-size:11px;letter-spacing:0;opacity:.85}
.m-kpi .kp-r.on{background:var(--raised);box-shadow:inset 3px 0 0 var(--gold)}
.m-kpi .kp-n{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.m-kpi .kp-nr{display:inline-block;border:1.5px dashed var(--fg2);border-radius:5px;padding:0 5px;margin-right:-7px;color:var(--fg2)}
.m-kpi .kp-note{display:flex;align-items:center;gap:10px;margin-top:10px;padding:9px 12px;border:1px dashed var(--line);border-radius:8px;font-size:13.5px;line-height:1.4;color:var(--muted)}
.m-kpi .kp-note i{flex:none;width:16px;height:16px;border:1.5px dashed var(--fg2);border-radius:4px}

.m-kpi .mp-vis-h{flex-wrap:wrap;row-gap:2px}
.m-kpi .kp-rc{display:flex;flex-direction:column;gap:16px}
.m-kpi .kp-cap{font-family:var(--mono);font-size:12px;letter-spacing:.06em;color:var(--muted)}
.m-kpi .kp-lv{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:3px;margin-top:4px;font-family:var(--mono);font-size:12.5px;color:var(--fg2);text-align:center}
.m-kpi .kp-scale{margin-bottom:-6px}
.m-kpi .kp-mh{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 10px}
.m-kpi .kp-mh b{font-size:15px;font-weight:600}
.m-kpi .kp-meta{font-family:var(--mono);font-size:12.5px;color:var(--muted);white-space:nowrap}
.m-kpi .kp-bd{margin-left:auto;font-size:12.5px;line-height:1.5;color:var(--muted);white-space:nowrap}
.m-kpi .kp-bd.gap{background:var(--gold);color:var(--on-gold);font-weight:600;border-radius:999px;padding:1px 10px}
.m-kpi .kp-bd.few{border:1.5px dashed var(--fg2);color:var(--fg2);border-radius:999px;padding:0 9px}
.m-kpi .kp-tr{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:3px;height:22px;margin-top:7px}
.m-kpi .kp-tr i{border-radius:4px;background:var(--raised)}
.m-kpi .kp-tr i.on{background:var(--r2);box-shadow:inset 0 0 0 2px var(--fg2)}
.m-kpi .kp-tr .dot{position:absolute;top:50%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:var(--action);box-shadow:0 0 0 2px var(--surface);z-index:2}
.m-kpi .kp-tr .dot.gap{width:18px;height:18px;margin:-9px 0 0 -9px;background:var(--gold);box-shadow:0 0 0 2px var(--surface),0 0 0 4px var(--fg)}
.m-kpi .kp-tr .dot.few{width:16px;height:16px;margin:-8px 0 0 -8px;background:var(--surface);border:2px dashed var(--fg);box-shadow:none}
.m-kpi .kp-tr .gapl{position:absolute;top:50%;height:0;margin-top:-1px;border-top:2px dashed var(--fg);z-index:1;transform-origin:right center}
.m-kpi .kp-ax{position:relative;height:18px;margin-top:-8px;font-family:var(--mono);font-size:12px;color:var(--muted)}
.m-kpi .kp-ax span{position:absolute;top:0;transform:translateX(-50%)}
.m-kpi .kp-ax+.kp-cap{text-align:right;margin-top:-12px}
.m-kpi .kp-leg{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:16px;font-size:13px;color:var(--muted)}
.m-kpi .kp-leg span{display:inline-flex;align-items:center;gap:7px}
.m-kpi .kp-leg i{flex:none;display:inline-block;border-radius:50%}
.m-kpi .kp-leg i.b{width:20px;height:12px;border-radius:3px;background:var(--r2);box-shadow:inset 0 0 0 2px var(--fg2)}
.m-kpi .kp-leg i.m{width:11px;height:11px;background:var(--action)}
.m-kpi .kp-leg i.g{width:11px;height:11px;background:var(--gold);box-shadow:0 0 0 2px var(--fg)}
.m-kpi .kp-leg i.f{width:12px;height:12px;border:2px dashed var(--fg)}
.m-kpi .kp-foot{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-family:var(--mono);font-size:12.5px;line-height:1.5;color:var(--fg2)}
@media (prefers-reduced-motion: no-preference){
  .m-kpi .kp-tile{animation:rise .55s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
  .m-kpi .kp-tb .kp-r{animation:fade .5s ease-out both;animation-delay:var(--d,0ms)}
  .m-kpi .kp-nr{animation:snap .45s 2s cubic-bezier(.3,1.6,.5,1) both}
  .m-kpi .kp-note{animation:rise .5s 2.15s cubic-bezier(.2,.7,.2,1) both}
  .io-focus .m-kpi .mp-detail.in .kp-tr .dot{animation:pop .4s cubic-bezier(.3,1.6,.5,1) both;animation-delay:var(--d,0ms)}
  .io-focus .m-kpi .mp-detail.in .kp-tr .gapl{animation:sweep .6s .8s cubic-bezier(.6,0,.2,1) both}
  .io-focus .m-kpi .mp-detail.in .kp-bd.gap{animation:snap .45s 1.3s cubic-bezier(.3,1.6,.5,1) both}
}
@media (max-width:640px){
  .m-kpi .kp-tile{padding:11px 12px 12px}
  .m-kpi .kp-tile .v{font-size:28px}
  .m-kpi .kp-tb{font-size:13.5px}
  .m-kpi .kp-r{grid-template-columns:minmax(0,1fr) 4.2em 3.4em 2.9em;gap:4px;padding:7px 8px}
  .m-kpi .kp-meta{order:3;flex-basis:100%}
}
"""


def hero_mock(L, t):
    m = L['mock']
    tiles = ''.join(
        f'<div class="kp-tile" style="--d:{950 + n * 140}ms"><span class="k">{t(k)}</span>'
        f'<span class="v">{t(v)}<small>{t(u)}</small></span><span class="d">{t(d)}</span></div>'
        for n, (k, v, u, d) in enumerate(m['tiles']))
    head = ''.join(
        f'<span>{t(c)}{f"<small>{t(u)}</small>" if u else ""}</span>' for c, u in zip(m['cols'], m['units']))
    last = len(m['rows']) - 1

    def row(n, r):
        mtbf = t(r[2])
        return (f'<div class="kp-r{" on" if n == 0 else ""}" style="--d:{1250 + n * 120}ms"><span class="kp-n">{t(r[0])}</span>'
                f'<span>{t(r[1])}</span><span>{mtbf}</span><span>{t(r[3])}</span></div>')
    rows = ''.join(row(n, r) for n, r in enumerate(m['rows']))
    return f'''<div class="mock" role="img" aria-label="{t(m["aria"])}"><div class="mock-h"><b>{t(m["title"])}</b><span>{t(m["tag"])}</span></div>
<div class="kp-sel">{t(m["sel"])}</div>
<div class="kp-tiles">{tiles}</div>
<div class="kp-tb"><div class="kp-r hd">{head}</div>{rows}</div>
<div class="kp-note"><span>{t(m["nr"])}</span></div></div>'''


def detail_visual(L, t):
    m = L['mock']
    lv = ''.join(f'<span>{n}</span>' for n in range(5, 0, -1))
    out = []
    for k, (mode, meta, x, band, state, badge) in enumerate(m['modes']):
        segs = ''.join('<i class="on"></i>' if s == band else '<i></i>' for s in range(5))
        marks = ''
        if x is not None:
            if state == 'gap':
                # dashed link from the measured MTBF to the start of the rated band (band b starts at b x 20 %)
                marks += f'<span class="gapl" style="left:{x}%;width:{band * 20 - x}%"></span>'
            marks += f'<span class="dot {state}" style="left:{x}%;--d:{250 + k * 140}ms"></span>'
        out.append(f'<div class="kp-m"><div class="kp-mh"><b>{t(mode)}</b><span class="kp-meta">{t(meta)}</span>'
                   f'<span class="kp-bd {state}">{t(badge)}</span></div><div class="kp-tr">{segs}{marks}</div></div>')
    ticks = ''.join(f'<span style="left:{20 * (n + 1)}%">{t(v)}</span>' for n, v in enumerate(m['ticks']))
    lg = m['leg']
    return f'''<div class="mp-vis-h"><b>{t(m["dv_title"])}</b><span>{t(m["tag"])}</span></div>
<div class="kp-rc" role="img" aria-label="{t(m["dv_aria"])}">
<div class="kp-scale" aria-hidden="true"><div class="kp-cap">{t(m["dv_lv"])}</div><div class="kp-lv">{lv}</div></div>
{''.join(out)}
<div class="kp-ax" aria-hidden="true">{ticks}</div><div class="kp-cap" aria-hidden="true">{t(m["dv_ax"])}</div>
</div>
<div class="kp-leg" aria-hidden="true"><span><i class="b"></i>{t(lg[0])}</span><span><i class="m"></i>{t(lg[1])}</span><span><i class="g"></i>{t(lg[2])}</span><span><i class="f"></i>{t(lg[3])}</span></div>
<div class="kp-foot">{t(m["foot"])}</div>'''
