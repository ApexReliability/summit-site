# -*- coding: utf-8 -*-
"""Module 05 · Vue de priorisation / Prioritization view. Same shape as mods/m_amdec.py (the reference).

Hero mock: the priority table, assets ranked by score, with coverage markers (FMECA, plan, spare parts)
and a plan-effectiveness icon per asset. Detail visual: the priority score explained on two pumps,
as two waterfalls side by side (raw score, FMECA bonus, plan, final score).

Worked example (fictional): score = (risk + facts) x (1 - coverage).
Both pumps: raw 60, FMECA bonus 15%, active plan bonus 10% -> 60 x 0.75 = 45.
P-201's plan is ineffective: plan bonus lost and a 5-point coverage penalty -> coverage 15 - 5 = 10% -> 60 x 0.90 = 54.
P-202's plan is effective -> stays at 45. P-201 comes first.
"""
FR = dict(
 meta_title="Vue de priorisation · Summit RMS",
 meta_desc="Une vue qui classe vos équipements par le risque : criticité AMDEC, historique des pannes et couverture déjà en place. Un plan inefficace ne rassure plus. Démo sur demande.",
 h1_a="Classez vos équipements par le ", h1_em="risque", h1_b=", pas par le coût.",
 lead="Summit RMS croise la criticité, l'historique des pannes et ce qui est déjà en place (AMDEC, plan, pièces). Les équipements exposés et peu couverts passent en tête de liste.",
 pains_h2="Le classement par le coût cache les équipements à risque.",
 pains=[
  ("Un classement par le coût", "Les classements ABC de la GMAO trient les équipements par coût d'intervention. Un équipement critique qui coûte peu passe sous le radar."),
  ("Trois sources, aucune vue", "La criticité est dans l'AMDEC, les pannes dans la GMAO, le plan ailleurs. Rien ne les réunit pour dire quel équipement traiter d'abord."),
  ("Un plan qui rassure à tort", "Un équipement qui a un plan de maintenance semble traité. Si le plan n'empêche pas les pannes, le risque reste là, mais il ne se voit plus."),
 ],
 steps_h2="Le score de priorité, terme par terme",
 steps=[
  ("Le risque, depuis l'AMDEC", "Chaque équipement part de son mode de défaillance le plus risqué, rapporté au maximum de l'échelle de cotation. Sans AMDEC, sa classe de criticité donne une valeur par défaut : un risque inconnu n'est pas nul."),
  ("Les faits, depuis l'historique", "Ses arrêts, ses pannes et ses temps de réparation s'ajoutent au risque, chacun comparé aux autres équipements du même niveau. Cette part du score se met à jour à chaque ordre de travail rattaché. Les arrêts planifiés ne comptent pas."),
  ("La couverture, en déduction", "Ce qui est déjà en place réduit le score. Par défaut, 15 % pour une AMDEC, 10 % pour un plan de maintenance actif et 5 % pour des pièces de rechange renseignées. Une couverture partielle compte pour moitié."),
  ("Le plan, selon son efficacité", "Un plan efficace garde son bonus. Un plan à surveiller n'en garde que la moitié. Un plan inefficace le perd, avec une petite pénalité."),
 ],
 detail_h2="Un plan qui ne fonctionne pas ne doit pas rassurer",
 detail_p="Deux pompes au même score brut de 60, chacune avec une AMDEC et un plan actif, descendent toutes deux à 45. Puis l'efficacité du plan entre en jeu : celui de la P-201 est inefficace, celui de la P-202 efficace. La P-201 remonte à 54 et passe devant.",
 detail_points=[
  ("Efficace ou non concluant :", "le plan garde tout son bonus. Un plan tout neuf n'est jamais pénalisé, pour ne pas décourager d'en créer un."),
  ("À surveiller :", "le plan ne garde que la moitié de son bonus."),
  ("Inefficace :", "le bonus est perdu et une petite pénalité s'applique, 5 points de couverture par défaut. Vous la réglez dans les paramètres, et 0 la désactive."),
 ],
 feats_h2="Ce que vous faites avec la vue de priorisation",
 feats=[
  ("Score", "Un score par équipement", "Le risque issu de l'AMDEC et les faits issus de l'historique des pannes, diminués de ce qui est déjà en place."),
  ("Historique", "Les pannes, pas les arrêts planifiés", "Seules les pannes comptent dans les faits. Un arrêt planifié ne fait pas monter un équipement dans la liste."),
  ("Couverture", "Ce qui est déjà en place", "AMDEC, plan de maintenance actif, pièces de rechange renseignées : la couverture réduit le score, pour que l'effort aille d'abord là où rien ne protège encore."),
  ("Efficacité", "L'efficacité du plan compte", "Le bonus du plan est entier s'il est efficace ou non concluant, réduit de moitié s'il est à surveiller, perdu avec une pénalité s'il est inefficace."),
  ("Lecture", "Tableau de priorité et matrice", "Les icônes d'efficacité figurent dans le tableau et dans l'infobulle de la matrice. Une fenêtre explique chaque icône, et le code de l'équipement accompagne chaque mode de défaillance."),
  ("Paramétrage", "Des poids réglables", "Les bonus de couverture et la pénalité se règlent dans les paramètres, où une pénalité à 0 la désactive. Les formules d'efficacité y sont expliquées."),
 ],
 data_h2="Les données que la vue croise",
 data_p="La vue de priorisation reprend ce que les autres modules contiennent déjà : l'AMDEC, l'historique des pannes, les plans et les pièces de rechange. Les poids du score se règlent dans les paramètres.",
 data=[
  ("Criticité AMDEC", "Les modes de défaillance de chaque équipement et leur cotation", 'imp'),
  ("Historique des pannes", "Pannes par équipement, hors arrêts planifiés", 'imp'),
  ("Plans de maintenance", "Plans actifs par équipement", 'imp'),
  ("Pièces de rechange", "Pièces montées sur chaque équipement de la branche", 'imp'),
  ("Efficacité du plan", "Efficace, non concluant, à surveiller ou inefficace", 'calc'),
  ("Score de priorité", "Calculé pour chaque équipement", 'calc'),
 ],
 flow_in=('kpi', "L'historique des pannes de chaque équipement."),
 flow_self="Un score de priorité par équipement : le risque et les faits, moins ce qui est déjà en place.",
 flow_out=('actions', "Les équipements à traiter en premier, là où un plan ou un niveau de stock est à revoir."),
 faq=[
  ("Pourquoi un équipement bien couvert descend-il dans la liste ?", "Parce que ce qui est déjà en place réduit son score : par défaut 15 % s'il a une AMDEC, 10 % s'il a un plan de maintenance actif et 5 % si ses pièces de rechange sont renseignées. L'effort va d'abord vers les équipements exposés et peu couverts."),
  ("Un plan tout neuf est-il pénalisé ?", "Non. Tant que son efficacité ne peut pas être établie, un plan garde tout son bonus. Créer un plan n'est jamais découragé."),
  ("Les arrêts planifiés comptent-ils ?", "Non. Les faits viennent des pannes seulement. Un arrêt planifié ne fait pas monter un équipement dans la liste."),
  ("Peut-on changer les poids du score ?", "Oui, dans les paramètres : les bonus de couverture comme la pénalité d'un plan inefficace, 5 points par défaut. Une pénalité à 0 la désactive."),
  ("Comment lire les icônes d'efficacité ?", "Une fenêtre d'explication dit ce que veut dire chaque icône. Vous les retrouvez dans le tableau de priorité et dans l'infobulle de la matrice."),
 ],
 cta_h2="Voyez où porter l'effort en premier",
 cta_p="En 30 minutes, nous vous montrons la vue de priorisation sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
 mock=dict(
  title="Tableau de priorité", tag="Données d'exemple",
  # (label, short label or None, full name or None)
  cols=[("#", None, "Rang"), ("Équipement", None, None), ("Couverture", "Couv.", "Couverture : AMDEC, plan, pièces"),
        ("Efficacité", "Eff.", "Efficacité du plan"), ("Score", None, "Score de priorité")],
  # (asset, score, (FMECA, plan, spares) in place, plan effectiveness: 'ok' | 'watch' | 'bad' | None when there is no plan)
  rows=[("Pompe P-104", 88, (1, 1, 0), 'bad'), ("Compresseur K-2", 71, (1, 0, 0), None),
        ("Convoyeur C-12", 54, (1, 1, 1), 'watch'), ("Presse PR-7", 32, (1, 1, 1), 'ok')],
  cov=("AMDEC", "Plan", "Pièces"),
  eff=dict(ok="Efficace", watch="À surveiller", bad="Inefficace"),
  aria="Exemple de tableau de priorité. 1, Pompe P-104, score 88 : AMDEC et plan en place, mais plan inefficace. 2, Compresseur K-2, 71 : AMDEC seule, pas de plan. 3, Convoyeur C-12, 54 : AMDEC, plan et pièces, plan à surveiller. 4, Presse PR-7, 32 : tout est en place et le plan est efficace.",
  wf_title="Le score, pas à pas",
  wf_x=("Brut", "AMDEC", "Plan", "Score"),
  wf=[dict(name="Pompe P-201", rank="1re", eff='bad', sub="Plan inefficace", cov=("Couverture", "15 − 5 = 10 %")),
      dict(name="Pompe P-202", rank="2e", eff='ok', sub="Plan efficace", cov=("Couverture", "15 + 10 = 25 %"))],
  wf_leg=("Bonus de couverture", "Bonus perdu", "Pénalité"),
  wf_foot=(("Score = (risque + faits)", "× (1 − couverture)"), ("P-201 : 60 × 0,90 = 54", "P-202 : 60 × 0,75 = 45")),
  wf_aria="Deux pompes au score brut de 60, chacune avec une AMDEC et un plan actif. Pompe P-201, plan inefficace : bonus AMDEC moins 9, bonus plan perdu, pénalité plus 3, score 54. Pompe P-202, plan efficace : bonus AMDEC moins 9, bonus plan moins 6, score 45. La P-201 passe en premier.",
 ),
)

EN = dict(
 meta_title="Prioritization view · Summit RMS",
 meta_desc="A view that ranks your assets by risk: FMECA criticality, failure history and the coverage already in place. An ineffective plan no longer reassures. Demo on request.",
 h1_a="Rank your assets by ", h1_em="risk", h1_b=", not by cost.",
 lead="Summit RMS combines criticality, failure history and what is already in place (FMECA, plan, spare parts). Exposed assets with little coverage rise to the top of the list.",
 pains_h2="Ranking by cost hides the assets at risk.",
 pains=[
  ("Ranked by cost", "CMMS ABC rankings sort assets by intervention cost. A critical asset that costs little goes unnoticed."),
  ("Three sources, no single view", "Criticality sits in the FMECA, failures in the CMMS, the plan somewhere else. Nothing brings them together to say which asset comes first."),
  ("A plan that falsely reassures", "An asset with a maintenance plan looks taken care of. If the plan does not prevent failures, the risk is still there, but nobody sees it."),
 ],
 steps_h2="The priority score, term by term",
 steps=[
  ("Risk, from the FMECA", "Each asset starts from the riskiest failure mode in its FMECA, relative to the top of the rating scale. With no FMECA, its criticality class gives a default value: an unknown risk is not zero."),
  ("Facts, from history", "Its downtime, failures and repair times are added to the risk, each compared with the other assets at the same level. This part of the score updates with every linked work order. Planned stops do not count."),
  ("Coverage, deducted", "What is already in place lowers the score. By default, 15% for an FMECA, 10% for an active maintenance plan and 5% for recorded spare parts. Partial coverage counts for half."),
  ("The plan, by its effectiveness", "An effective plan keeps its bonus. A plan to watch keeps half of it. An ineffective plan loses it and takes a small penalty."),
 ],
 detail_h2="A plan that does not work should not reassure you",
 detail_p="Two pumps with the same raw score of 60, each with an FMECA and an active plan, both drop to 45. Then plan effectiveness comes in: P-201's plan is ineffective, P-202's is effective. P-201 goes back up to 54 and moves ahead.",
 detail_points=[
  ("Effective or inconclusive:", "the plan keeps its full bonus. A brand-new plan is never penalised, so creating one is never discouraged."),
  ("To watch:", "the plan keeps half of its bonus."),
  ("Ineffective:", "the bonus is lost and a small penalty applies, 5 coverage points by default. You set it in the settings, and 0 turns it off."),
 ],
 feats_h2="What you do with the prioritization view",
 feats=[
  ("Score", "One score per asset", "Risk from the FMECA plus facts from failure history, reduced by what is already in place."),
  ("History", "Failures, not planned stops", "Only failures count as facts. A planned stop does not move an asset up the list."),
  ("Coverage", "What is already in place", "FMECA, active maintenance plan, recorded spare parts: coverage lowers the score, so effort goes first where nothing protects the asset yet."),
  ("Effectiveness", "Plan effectiveness counts", "The plan bonus is full if the plan is effective or inconclusive, halved if it needs watching, and lost with a penalty if it is ineffective."),
  ("Reading", "Priority table and matrix", "Effectiveness icons show in the table and in the matrix tooltip. A window explains each icon, and the asset code sits next to each failure mode."),
  ("Settings", "Adjustable weights", "Coverage bonuses and the penalty are set in the settings, where a penalty of 0 turns it off. The effectiveness formulas are explained there."),
 ],
 data_h2="The data the view combines",
 data_p="The prioritization view builds on what the other modules already hold: the FMECA, failure history, plans and spare parts. Score weights are set in the settings.",
 data=[
  ("FMECA criticality", "Each asset's failure modes and their ratings", 'imp'),
  ("Failure history", "Failures per asset, excluding planned stops", 'imp'),
  ("Maintenance plans", "Active plans per asset", 'imp'),
  ("Spare parts", "Parts fitted on each asset in the branch", 'imp'),
  ("Plan effectiveness", "Effective, inconclusive, to watch or ineffective", 'calc'),
  ("Priority score", "Calculated for each asset", 'calc'),
 ],
 flow_in=('kpi', "Each asset's failure history."),
 flow_self="A priority score per asset: risk and facts, less what is already in place.",
 flow_out=('actions', "The assets to deal with first, where a plan or a stock level needs reworking."),
 faq=[
  ("Why does a well-covered asset move down the list?", "Because what is already in place lowers its score: by default 15% if it has an FMECA, 10% if it has an active maintenance plan and 5% if its spare parts are recorded. Effort goes first to exposed assets with little coverage."),
  ("Is a brand-new plan penalised?", "No. As long as its effectiveness cannot be established, a plan keeps its full bonus. Creating a plan is never discouraged."),
  ("Do planned stops count?", "No. Facts come from failures only. A planned stop does not move an asset up the list."),
  ("Can we change the score weights?", "Yes, in the settings: the coverage bonuses as well as the penalty for an ineffective plan, 5 points by default. A penalty of 0 turns it off."),
  ("How do I read the effectiveness icons?", "An explanation window says what each icon means. You find them in the priority table and in the matrix tooltip."),
 ],
 cta_h2="See where to focus first",
 cta_p="In 30 minutes, we show you the prioritization view on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
 mock=dict(
  title="Priority table", tag="Sample data",
  cols=[("#", None, "Rank"), ("Asset", None, None), ("Coverage", "Cov.", "Coverage: FMECA, plan, spare parts"),
        ("Effectiveness", "Eff.", "Plan effectiveness"), ("Score", None, "Priority score")],
  rows=[("Pump P-104", 88, (1, 1, 0), 'bad'), ("Compressor K-2", 71, (1, 0, 0), None),
        ("Conveyor C-12", 54, (1, 1, 1), 'watch'), ("Press PR-7", 32, (1, 1, 1), 'ok')],
  cov=("FMECA", "Plan", "Spares"),
  eff=dict(ok="Effective", watch="To watch", bad="Ineffective"),
  aria="Sample priority table. 1, Pump P-104, score 88: FMECA and plan in place, but the plan is ineffective. 2, Compressor K-2, 71: FMECA only, no plan. 3, Conveyor C-12, 54: FMECA, plan and spares, plan to watch. 4, Press PR-7, 32: everything is in place and the plan is effective.",
  wf_title="The score, step by step",
  wf_x=("Raw", "FMECA", "Plan", "Score"),
  wf=[dict(name="Pump P-201", rank="1st", eff='bad', sub="Ineffective plan", cov=("Coverage", "15 − 5 = 10%")),
      dict(name="Pump P-202", rank="2nd", eff='ok', sub="Effective plan", cov=("Coverage", "15 + 10 = 25%"))],
  wf_leg=("Coverage bonus", "Bonus lost", "Penalty"),
  wf_foot=(("Score = (risk + facts)", "× (1 − coverage)"), ("P-201: 60 × 0.90 = 54", "P-202: 60 × 0.75 = 45")),
  wf_aria="Two pumps with a raw score of 60, each with an FMECA and an active plan. Pump P-201, ineffective plan: FMECA bonus minus 9, plan bonus lost, penalty plus 3, score 54. Pump P-202, effective plan: FMECA bonus minus 9, plan bonus minus 6, score 45. P-201 comes first.",
 ),
)

CSS = r"""
/* module 05: priority table with coverage and plan effectiveness (hero), priority score as two waterfalls (detail) */
/* one grid for the whole table: rows are subgrids, so the header and every row share the same column widths */
.m-priorisation .mock{container-type:inline-size}
.m-priorisation .pz{font-size:14px;display:grid;grid-template-columns:auto minmax(0,1fr) auto auto auto;column-gap:12px}
.m-priorisation .pz-row{grid-column:1 / -1;display:grid;grid-template-columns:1.7em minmax(0,1fr) 68px 4.6em 3.6em;grid-template-columns:subgrid;row-gap:8px;align-items:center;padding:10px 10px 11px;border-radius:8px}
.m-priorisation .pz-head{font-family:var(--mono);font-size:11.5px;letter-spacing:.06em;color:var(--muted);padding-block:0 4px}
.m-priorisation .pz-head abbr{text-decoration:none}
.m-priorisation .pz-head .sh{display:none}
.m-priorisation .pz-head>span:nth-child(3),.m-priorisation .pz-head>span:nth-child(4){text-align:center}
.m-priorisation .pz-head>span:last-child{text-align:right;white-space:nowrap}
.m-priorisation .pz-head>span:last-child abbr::after{content:" ↓"}
.m-priorisation .pz-row.hot{background:var(--raised)}
.m-priorisation .pz-rk{font-family:var(--mono);font-size:12px;color:var(--muted)}
.m-priorisation .pz-n{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:500}
.m-priorisation .pz-cov{display:flex;gap:4px;justify-content:center}
.m-priorisation .pz-c{flex:none;width:20px;height:20px;border-radius:5px;display:grid;place-items:center;background:var(--action);color:var(--on-action)}
.m-priorisation .pz-c svg{width:12px;height:12px}
.m-priorisation .pz-c.off{background:transparent;color:var(--muted);border:1.5px dashed var(--mist)}
.m-priorisation .pz-c.off svg{opacity:.6}
.m-priorisation .pz-eff{display:flex;justify-content:center}
.m-priorisation .pz-e{flex:none;position:relative;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;border:2px solid var(--fg2);color:var(--fg2)}
.m-priorisation .pz-e svg{width:12px;height:12px}
.m-priorisation .pz-e.watch{background:linear-gradient(90deg,var(--fg2) 50%,transparent 50%)}
.m-priorisation .pz-e.bad{background:var(--gold);border-color:var(--gold);color:var(--on-gold)}
.m-priorisation .pz-e.none{border:0;width:12px;height:2px;border-radius:1px;background:var(--mist)}
.m-priorisation .pz-row .pz-e.bad::after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid var(--gold);opacity:0}
.m-priorisation .pz-sc{font-family:var(--mono);font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.m-priorisation .pz-bar{grid-column:2 / -1;height:6px;border-radius:3px;background:var(--raised);overflow:hidden}
.m-priorisation .pz-row.hot .pz-bar{background:var(--surface)}
.m-priorisation .pz-bar i{display:block;height:100%;border-radius:3px;background:var(--action)}
.m-priorisation .pz-row.hot .pz-bar i{background:var(--gold)}
.m-priorisation .pz-leg{display:flex;flex-direction:column;gap:8px;margin-top:14px;padding-top:14px;border-top:1px solid var(--line);font-size:12.5px;color:var(--muted)}
.m-priorisation .pz-leg div{display:flex;flex-wrap:wrap;gap:6px 16px}
.m-priorisation .pz-leg span{display:inline-flex;align-items:center;gap:7px}
.m-priorisation .pz-leg .pz-c,.m-priorisation .pz-leg .pz-e{width:16px;height:16px}
.m-priorisation .pz-leg .pz-e{border-width:1.5px}
.m-priorisation .pz-leg svg{width:10px;height:10px}
@container (max-width:400px){
  .m-priorisation .pz{column-gap:8px}
  .m-priorisation .pz-row{padding:9px 8px 10px}
  .m-priorisation .pz-head{padding-block:0 4px}
  .m-priorisation .pz-head .lg{display:none}
  .m-priorisation .pz-head .sh{display:inline}
  .m-priorisation .pz-c{width:18px;height:18px}
  .m-priorisation .pz-e:not(.none){width:18px;height:18px}
  .m-priorisation .pz-c svg,.m-priorisation .pz-e svg{width:11px;height:11px}
  .m-priorisation .pz-leg div{gap:6px 12px}
}
@container (max-width:330px){
  .m-priorisation .pz{column-gap:6px;font-size:13px}
  .m-priorisation .pz-cov{gap:3px}
  .m-priorisation .pz-row .pz-c,.m-priorisation .pz-row .pz-e:not(.none){width:16px;height:16px}
  .m-priorisation .pz-row .pz-c svg,.m-priorisation .pz-row .pz-e svg{width:10px;height:10px}
  .m-priorisation .pz-head>span:last-child abbr::after{content:none}
}

/* detail: two waterfalls, scale 0 to 70 so the raw score of 60 leaves room for its label */
.m-priorisation .pzw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.m-priorisation .pzw-c{min-width:0;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:14px 12px 12px;container-type:inline-size}
.m-priorisation .pzw-h{display:flex;justify-content:space-between;align-items:center;gap:8px}
.m-priorisation .pzw-h b{font-size:14.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.m-priorisation .pzw-rk{flex:none;font-family:var(--mono);font-size:12px;font-weight:600;border-radius:5px;padding:1px 7px;background:var(--raised);color:var(--fg2)}
.m-priorisation .pzw-c.x .pzw-rk{background:var(--gold);color:var(--on-gold)}
.m-priorisation .pzw-s{display:flex;align-items:center;gap:7px;margin-top:6px;font-size:13px;color:var(--muted);line-height:1.3}
.m-priorisation .pzw-s .pz-e{width:16px;height:16px;border-width:1.5px}
.m-priorisation .pzw-s .pz-e svg{width:10px;height:10px}
.m-priorisation .pzw-p{position:relative;height:clamp(150px,15vw,176px);display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:12px;border-bottom:1.5px solid var(--mist)}
.m-priorisation .pzw-p>div{position:relative}
.m-priorisation .pzw-b{position:absolute;left:17%;right:17%;bottom:calc(var(--b,0) * 100% / 70);height:calc(var(--h) * 100% / 70);border-radius:3px;transform-origin:bottom}
.m-priorisation .pzw-b.raw{background:var(--mist);border-radius:3px 3px 0 0}
.m-priorisation .pzw-b.dec{border:1.5px solid var(--action);background:repeating-linear-gradient(135deg,var(--action) 0 2px,transparent 2px 5px);transform-origin:top}
.m-priorisation .pzw-b.lost{border:1.5px dashed var(--muted);transform-origin:top}
.m-priorisation .pzw-b.pen{background:var(--gold)}
.m-priorisation .pzw-b.fin{background:var(--action);border-radius:3px 3px 0 0}
.m-priorisation .pzw-c.x .pzw-b.fin{background:var(--gold)}
.m-priorisation .pzw-l{position:absolute;left:83%;width:34%;bottom:calc(var(--y) * 100% / 70);border-top:1.5px dotted var(--muted)}
.m-priorisation .pzw-v{position:absolute;left:-4px;right:-4px;bottom:calc(var(--y) * 100% / 70);padding-bottom:4px;text-align:center;font-family:var(--mono);font-size:12px;line-height:1;color:var(--fg);font-variant-numeric:tabular-nums}
.m-priorisation .pzw-v.dn{bottom:auto;top:calc((70 - var(--y)) * 100% / 70);padding:4px 0 0;color:var(--muted)}
.m-priorisation .pzw-v.big{font-size:15px;font-weight:600}
.m-priorisation .pzw-x{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:7px;font-family:var(--mono);font-size:11px;color:var(--muted);text-align:center}
.m-priorisation .pzw-cv{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 8px;margin-top:10px;padding-top:9px;border-top:1px solid var(--line);font-family:var(--mono);font-size:12px;color:var(--fg2)}
.m-priorisation .pzw-cv span{white-space:nowrap}
@container (max-width:170px){
  .m-priorisation .pzw-x{font-size:10px;letter-spacing:-.02em}
  .m-priorisation .pzw-v{font-size:11px}
  .m-priorisation .pzw-v.big{font-size:14px}
  .m-priorisation .pzw-cv{font-size:11px}
  .m-priorisation .pzw-s{font-size:12.5px}
  .m-priorisation .pzw-h{gap:6px}
  .m-priorisation .pzw-h b{font-size:13.5px}
  .m-priorisation .pzw-rk{font-size:11.5px;padding:1px 5px}
}
@container (max-width:130px){.m-priorisation .pzw-h b{font-size:12.5px}.m-priorisation .pzw-x{font-size:9.5px}}
.m-priorisation .pzw-leg{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:14px;font-size:13px;color:var(--muted)}
.m-priorisation .pzw-leg span{display:inline-flex;align-items:center;gap:7px}
.m-priorisation .pzw-leg i{flex:none;display:inline-block;width:14px;height:10px;border-radius:2px}
.m-priorisation .pzw-leg i.dec{border:1.5px solid var(--action);background:repeating-linear-gradient(135deg,var(--action) 0 2px,transparent 2px 5px)}
.m-priorisation .pzw-leg i.lost{border:1.5px dashed var(--muted)}
.m-priorisation .pzw-leg i.pen{background:var(--gold)}
.m-priorisation .pzw-foot{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-family:var(--mono);font-size:12.5px;color:var(--fg2);display:flex;flex-direction:column;gap:4px}
.m-priorisation .pzw-foot>span{display:flex;flex-wrap:wrap;column-gap:18px}
.m-priorisation .pzw-foot>span:first-child{column-gap:.6em}
.m-priorisation .pzw-foot span span{white-space:nowrap}

@media (prefers-reduced-motion: no-preference){
  .m-priorisation .pz-bar i{animation:fill 1s cubic-bezier(.25,.8,.25,1) both;animation-delay:var(--d,0ms)}
  .m-priorisation .pz-row .pz-c,.m-priorisation .pz-row .pz-e{animation:pop .35s cubic-bezier(.3,1.6,.5,1) both;animation-delay:var(--d,0ms)}
  .m-priorisation .pz-row.hot .pz-e.bad{animation:snap .45s 1.95s cubic-bezier(.3,1.6,.5,1) both}
  .m-priorisation .pz-row.hot .pz-e.bad::after{animation:ring 1s 2.3s ease-out 1}
  .m-priorisation .pz-leg{animation:rise .6s 1.5s cubic-bezier(.2,.7,.2,1) both}
  .io-focus .m-priorisation .mp-detail.in .pzw-b{animation:pzw-up .5s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
  .io-focus .m-priorisation .mp-detail.in .pzw-v,.io-focus .m-priorisation .mp-detail.in .pzw-l{animation:fade .35s ease-out both;animation-delay:var(--d,0ms)}
  .io-focus .m-priorisation .mp-detail.in .pzw-c.x .pzw-rk{animation:snap .45s 2s cubic-bezier(.3,1.6,.5,1) both}
}
@keyframes pzw-up{from{transform:scaleY(0)}}
@media (max-width:640px){.m-priorisation .pzw{gap:10px}.m-priorisation .pzw-c{padding:12px 10px 10px}.m-priorisation .pzw-leg{gap:6px 14px}}
"""

ICO = dict(
 fm='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="1.5" stroke="currentColor" stroke-width="1.7"/><path d="M2 6.5h12M2 10.5h12M6.5 2v12" stroke="currentColor" stroke-width="1.7"/></svg>',
 plan='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><rect x="2" y="3.5" width="12" height="10.5" rx="1.5" stroke="currentColor" stroke-width="1.7"/><path d="M2 7.5h12M5.5 1.8v3.4M10.5 1.8v3.4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
 sp='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 1.8 13.4 4.9v6.2L8 14.2 2.6 11.1V4.9Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><circle cx="8" cy="8" r="2.1" stroke="currentColor" stroke-width="1.7"/></svg>',
 ok='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="m3.8 8.4 2.7 2.7L12.2 5.3" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 bad='<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="m4.8 4.8 6.4 6.4m0-6.4-6.4 6.4" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
)
COV_ICO = ('fm', 'plan', 'sp')


def _eff(kind, d=None):
    st = f' style="--d:{d}ms"' if d is not None else ''
    if kind is None:
        return f'<i class="pz-e none"{st}></i>'
    return f'<i class="pz-e {kind}"{st}>{ICO.get(kind, "")}</i>'


def _head(cell, t):
    lab, short, full = cell
    if short:
        inner = f'<span class="lg">{t(lab)}</span><span class="sh">{t(short)}</span>'
    else:
        inner = t(lab)
    return f'<span><abbr title="{t(full)}">{inner}</abbr></span>' if full else f'<span>{inner}</span>'


def hero_mock(L, t):
    m = L['mock']
    head = ''.join(_head(c, t) for c in m['cols'])
    rows = []
    for k, (name, score, cov, eff) in enumerate(m['rows']):
        d = 700 + k * 140
        marks = ''.join(
            f'<i class="pz-c{"" if on else " off"}" style="--d:{1000 + k * 140 + j * 70}ms">{ICO[COV_ICO[j]]}</i>'
            for j, on in enumerate(cov))
        rows.append(
            f'<div class="pz-row{" hot" if k == 0 else ""}"><span class="pz-rk">{k + 1:02d}</span><span class="pz-n">{t(name)}</span>'
            f'<span class="pz-cov">{marks}</span><span class="pz-eff">{_eff(eff, 1350 + k * 140)}</span>'
            f'<span class="pz-sc s" style="--to:{score};--d:{d}ms"></span>'
            f'<span class="pz-bar"><i style="width:{score}%;--d:{d}ms"></i></span></div>')
    leg_cov = ''.join(f'<span><i class="pz-c">{ICO[COV_ICO[j]]}</i>{t(lab)}</span>' for j, lab in enumerate(m['cov']))
    leg_eff = ''.join(f'<span>{_eff(k)}{t(m["eff"][k])}</span>' for k in ('ok', 'watch', 'bad'))
    return f'''<div class="mock" role="img" aria-label="{t(m["aria"])}"><div class="mock-h"><b>{t(m["title"])}</b><span>{t(m["tag"])}</span></div>
<div class="pz"><div class="pz-row pz-head">{head}</div>{"".join(rows)}</div>
<div class="pz-leg" aria-hidden="true"><div>{leg_cov}</div><div>{leg_eff}</div></div></div>'''


def _bar(cls, b, h, d):
    return f'<i class="pzw-b {cls}" style="--b:{b};--h:{h};--d:{d}ms"></i>'


def _val(txt, y, d, cls=''):
    return f'<span class="pzw-v{(" " + cls) if cls else ""}" style="--y:{y};--d:{d}ms">{txt}</span>'


def _line(y, d):
    return f'<b class="pzw-l" style="--y:{y};--d:{d}ms"></b>'


def _chart(w, x, ineffective, t):
    """One waterfall: raw 60, FMECA bonus -9 (15%), then the plan step, then the final score.
    Ineffective plan: the -6 plan bonus (10%) is not granted and a 5-point coverage penalty adds +3."""
    fin = 54 if ineffective else 45
    c1 = _bar('raw', 0, 60, 150) + _val('60', 60, 450) + _line(60, 500)
    c2 = _bar('dec', 51, 9, 450) + _val('−9', 60, 750) + _line(51, 800)
    if ineffective:
        c3 = (_bar('lost', 45, 6, 750) + _val('−6', 45, 1050, 'dn')
              + _bar('pen', 51, 3, 1100) + _val('+3', 54, 1350) + _line(54, 1400))
    else:
        c3 = _bar('dec', 45, 6, 750) + _val('−6', 51, 1050) + _line(45, 1100)
    c4 = _bar('fin', 0, fin, 1400) + _val(str(fin), fin, 1750, 'big')
    cols = ''.join(f'<div>{c}</div>' for c in (c1, c2, c3, c4))
    xl = ''.join(f'<span>{t(s)}</span>' for s in x)
    return (f'<div class="pzw-c{" x" if ineffective else ""}"><div class="pzw-h"><b>{t(w["name"])}</b><span class="pzw-rk">{t(w["rank"])}</span></div>'
            f'<div class="pzw-s">{_eff(w["eff"])}<span>{t(w["sub"])}</span></div>'
            f'<div class="pzw-p">{cols}</div><div class="pzw-x">{xl}</div>'
            f'<div class="pzw-cv"><span>{t(w["cov"][0])}</span><span>{t(w["cov"][1])}</span></div></div>')


def detail_visual(L, t):
    m = L['mock']
    a, b = m['wf']
    charts = _chart(a, m['wf_x'], True, t) + _chart(b, m['wf_x'], False, t)
    leg = ''.join(f'<span><i class="{c}"></i>{t(s)}</span>' for c, s in zip(('dec', 'lost', 'pen'), m['wf_leg']))
    f1, f2 = m['wf_foot']
    foot = (f'<span>{"".join(f"<span>{t(s)}</span>" for s in f1)}</span>'
            f'<span>{"".join(f"<span>{t(s)}</span>" for s in f2)}</span>')
    return f'''<div class="mp-vis-h"><b>{t(m["wf_title"])}</b><span>{t(m["tag"])}</span></div>
<div class="pzw" role="img" aria-label="{t(m["wf_aria"])}">{charts}</div>
<div class="pzw-leg" aria-hidden="true">{leg}</div>
<div class="pzw-foot">{foot}</div>'''
