# -*- coding: utf-8 -*-
"""Module 03 · Actions depuis l'AMDEC / Actions from the FMECA.
Same shape as mods/m_amdec.py (the reference): FR and EN with the same keys, CSS scoped under .m-actions,
hero_mock(L, t) = a failure mode's action panel, detail_visual(L, t) = the plan effectiveness block.
Class prefixes: .ac- (hero action panel), .ae- (effectiveness block).
"""
NB = ' '  # no-break space: keeps "60 %" together in French; t() only handles the spaces before : ; ? !

FR = dict(
 meta_title="Actions depuis l'AMDEC · Summit RMS",
 meta_desc="Depuis un mode de défaillance, ajustez le plan de maintenance et les stocks minimums selon la criticité, puis vérifiez que le plan réduit vraiment les pannes. Démo sur demande.",
 h1_a="Agissez depuis l'AMDEC, puis voyez si votre plan ", h1_em="tient ses promesses", h1_b=".",
 lead="Depuis un mode de défaillance, ajustez le plan de maintenance et les quantités minimales de pièces de rechange selon la criticité. Chaque plan reçoit ensuite une note sur 100 : réduit-il vraiment les pannes qu'il doit éviter ?",
 pains_h2="Le plan de maintenance est rarement relié aux pannes qu'il doit éviter.",
 pains=[
  ("Des décisions sans trace", "L'atelier AMDEC conclut qu'il faut lubrifier plus souvent, ou garder un roulement de plus en stock. La décision part dans un courriel, et le lien avec le mode de défaillance se perd."),
  ("Des stocks minimums hérités", "Les quantités minimales ont été fixées un jour, souvent sur la consommation passée. Elles ne suivent pas la criticité des modes de défaillance qu'elles couvrent."),
  ("Un plan jamais évalué", "Une gamme est ajoutée, puis on passe à autre chose. Personne ne vérifie, chiffres à l'appui, si les pannes visées ont vraiment baissé."),
 ],
 steps_h2="Du mode de défaillance au plan évalué",
 steps=[
  ("Partez du mode", "Ouvrez un mode de défaillance de l'AMDEC. Sa criticité et l'écart signalé sur son MTBF vous disent quoi traiter."),
  ("Créez les actions", "Reliez le mode à une gamme du plan de maintenance, avec sa fréquence, et ajustez la quantité minimale des pièces de rechange concernées."),
  ("Fixez la cible", "Chaque action porte une cotation révisée, avec une fréquence visée exprimée en MTBF : par exemple de 24 à 60 mois. L'objectif retenu pour juger le plan est la borne basse, ici 24 mois."),
  ("Mesurez l'effet", "Une fois le plan en place, sa fiche compare les pannes avant et après son démarrage, et donne une note d'efficacité sur 100."),
 ],
 detail_h2="Le plan est jugé sur les pannes qu'il doit éviter",
 detail_p="La fiche de chaque plan compare les pannes par an sur les modes qu'il couvre, avant et après son démarrage. Les autres modes de l'équipement servent de groupe témoin : une baisse d'activité ne passe pas pour un effet du plan.",
 detail_points=[
  ("Deux critères :", "60" + NB + "% pour la baisse des pannes sur les modes couverts, corrigée du groupe témoin, et 40" + NB + "% pour le MTBF mesuré après le plan face à l'objectif de l'AMDEC, tiré de l'occurrence révisée de l'action. Pondérations et seuils se règlent dans les paramètres, où les formules sont expliquées."),
  ("Des fenêtres comparables :", "jusqu'à 12 mois de chaque côté, de même durée, sans le premier cycle du plan (90 jours au plus). Le résultat est donné en pannes par an, puis en MTBF."),
  ("Pas de conclusion hâtive :", "moins de 3 pannes avant le plan, moins de 6 mois de recul, plus d'un tiers de pannes sans mode ou un résultat fragile, et le plan est dit non concluant, avec la raison affichée."),
 ],
 feats_h2="Ce que vous faites depuis l'AMDEC",
 feats=[
  ("Plan", "Un plan relié au mode", "Une action de type plan relie le mode de défaillance à une gamme, avec sa fréquence. Les versions de la gamme sont conservées."),
  ("Stock", "Des stocks minimums ajustés", "Depuis le mode, ajustez la quantité minimale des pièces de rechange selon la criticité. La décision repart ensuite vers votre GMAO."),
  ("Suivi", "La fiche du plan", "Statut brouillon, actif ou archivé, fréquence par gamme, équipements et composants visés. Un changement de fréquence ou de version de gamme devient un jalon."),
  ("Historique", "Démarrage et OT préventifs", "La date de démarrage vient de la GMAO, sinon de l'action finalisée, sinon d'une saisie, et reste modifiable. Les OT préventifs se rattachent à une gamme, par import ou à la main."),
  ("Efficacité", "Une note sur 100", "Efficace dès 70, à surveiller de 40 à 69, inefficace sous 40, ou non concluant avec sa raison. La fiabilité est dite en mots : résultat solide ou résultat fragile."),
  ("Priorisation", "Quand le plan échoue, l'équipement remonte", "Dans la vue de priorisation, un plan efficace ou non concluant garde son bonus de couverture, un plan à surveiller la moitié. Un plan inefficace le perd, avec une petite pénalité : son équipement remonte."),
 ],
 data_h2="Le plan, les pièces et l'historique",
 data_p="Le plan et les pièces viennent de votre GMAO ou se saisissent dans l'outil. L'efficacité se calcule sur les pannes déjà rattachées aux modes de défaillance.",
 data=[
  ("Plan de maintenance", "Gammes et leurs versions, fréquences, statut, équipements et composants visés", 'imp'),
  ("Date de démarrage du plan", "Importée de la GMAO, sinon date de l'action finalisée, sinon saisie ; toujours modifiable", 'imp'),
  ("OT préventifs", "Ordres de travail rattachés à une gamme du plan", 'imp'),
  ("Pièces de rechange", "Pièces liées au mode et leur quantité minimale", 'imp'),
  ("Actions AMDEC", "Type, statut daté, cotation révisée et MTBF visé", 'inp'),
  ("Pannes rattachées", "Date de détection, équipement et mode de défaillance", 'imp'),
  ("Note d'efficacité", "Calculée sur les pannes avant et après le démarrage du plan", 'calc'),
 ],
 flow_in=('amdec', "Les modes de défaillance à traiter, avec leur criticité et les écarts de MTBF signalés."),
 flow_self="Le plan et les stocks minimums ajustés depuis chaque mode, et l'efficacité mesurée de chaque plan.",
 flow_out=('cmms', "Les décisions de plan et de stock minimum, qui repartent vers votre GMAO."),
 faq=[
  ("Comment la note évite-t-elle les faux succès ?", "Les modes non couverts de l'équipement servent de groupe témoin, ou à défaut ceux des équipements voisins. Si toutes les pannes baissent, par exemple parce que l'équipement a moins tourné, la baisse n'est pas portée au crédit du plan. Et un résultat fragile n'est jamais affiché comme efficace."),
  ("Et un équipement neuf, sans historique ?", "Sans pannes avant le plan, il n'y a pas de baisse à mesurer. Le plan est alors jugé sur la seule cible de l'AMDEC : un compresseur neuf avec un MTBF mesuré de 9 mois, pour 24 mois visés, ne l'atteint pas."),
  ("Et les pannes sans mode de défaillance ?", "La fiche du plan en donne le nombre, avec un lien vers ces pannes dans l'historique. Au-delà d'un tiers de pannes sans mode, le plan est dit non concluant."),
  ("Deux plans peuvent-ils couvrir le même mode ?", "Oui. Le mode porte alors la mention « partagé avec… » sur la fiche de chaque plan, et le détail par mode donne ses pannes avant et après."),
 ],
 read=[("Lire l'article : le stock minimum de pièces de rechange par la criticité", 'stock-minimum-pieces-de-rechange')],
 cta_h2="Voyez si vos plans tiennent leurs promesses",
 cta_p="En 30 minutes, nous vous montrons les actions depuis l'AMDEC et l'efficacité des plans sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
 mock=dict(
  title="Usure roulement", tag="Données d'exemple",
  stats=(("Équipement", "Pompe P-104"), ("IPR", "24"), ("Risque résiduel", "B")),
  acts="Actions liées au mode", acts_n="2",
  plan=dict(kind="Plan préventif", name="Lubrification roulements", ver="v2", status="Actif",
            meta=("Tous les 3 mois", "Finalisée le 3 juin 2025"), target="Cible : MTBF de 24 à 60 mois",
            eff="Efficacité", chip="Efficace · 84/100", rel="résultat solide"),
  stock=dict(kind="Stock minimum", name="Roulement 6309", qty=("Qté min.", "1", "2"),
             meta="Quantité minimale ajustée selon la criticité"),
  foot="Décisions prêtes pour la GMAO",
  aria="Exemple de panneau d'actions pour l'usure roulement de la pompe P-104, d'IPR 24 et de risque résiduel B : une gamme de lubrification des roulements tous les 3 mois, plan actif, jugée efficace avec une note de 84 sur 100, et un stock minimum de roulements porté de 1 à 2.",
  ef_title="Efficacité du plan",
  ef_plan="Lubrification roulements · Pompe P-104", ef_start="Démarrage 3 juin 2025 · date de l'action finalisée",
  ef_score="84", ef_of="/100", ef_status="Efficace", ef_rel="résultat solide",
  ef_scale=(("Inefficace", "< 40", 40), ("À surveiller", "40 à 69", 30), ("Efficace", "dès 70", 30)),
  ef_chart="Pannes par an", ef_win=("12 mois avant", "12 mois après", "1er cycle exclu"),
  ef_rows=(("Modes couverts", "usure roulement", 4.0, 0.0), ("Groupe témoin", "autres modes de la pompe", 3.0, 4.0)),
  ef_dec=",", ef_before="Avant", ef_after="Après",
  ef_foot="Note = 60" + NB + "% baisse corrigée du groupe témoin + 40" + NB + "% MTBF face à l'objectif AMDEC (24 mois)",
  ef_aria="Efficacité du plan de lubrification des roulements de la pompe P-104 : sur le mode couvert, l'usure roulement, les pannes passent de 4 à 0 par an, tandis que le groupe témoin, les autres modes de la pompe, passe de 3 à 4. Note de 84 sur 100, efficace, résultat solide. Fenêtres de 12 mois avant et après, premier cycle exclu.",
 ),
)

EN = dict(
 meta_title="Actions from the FMECA · Summit RMS",
 meta_desc="From a failure mode, adjust the maintenance plan and minimum spare parts stock according to criticality, then check that the plan really reduces failures. Demo on request.",
 h1_a="Act from the FMECA, then see whether your plan ", h1_em="delivers", h1_b=".",
 lead="From a failure mode, adjust the maintenance plan and minimum spare parts quantities according to criticality. Each plan then gets a score out of 100: does it really reduce the failures it is meant to prevent?",
 pains_h2="A maintenance plan is rarely tied to the failures it is meant to prevent.",
 pains=[
  ("Decisions with no trail", "The FMECA workshop concludes that a bearing needs greasing more often, or that one more should be kept in stock. The decision goes out in an email, and the link to the failure mode is lost."),
  ("Inherited minimum stock", "Minimum quantities were set once, often on past usage. They do not follow the criticality of the failure modes they cover."),
  ("A plan nobody evaluates", "A routine is added, then everyone moves on. Nobody checks, with figures, whether the failures it targets have actually dropped."),
 ],
 steps_h2="From failure mode to a plan you can evaluate",
 steps=[
  ("Start from the mode", "Open an FMECA failure mode. Its criticality and any MTBF gap flagged on it tell you what to deal with."),
  ("Create the actions", "Link the mode to a maintenance plan routine, with its frequency, and adjust the minimum quantity of the spare parts involved."),
  ("Set the target", "Each action carries a revised rating, with a targeted frequency expressed as MTBF: for example 24 to 60 months. The plan is judged against the lower bound, here 24 months."),
  ("Measure the effect", "Once the plan is in place, its sheet compares failures before and after it started, and gives an effectiveness score out of 100."),
 ],
 detail_h2="The plan is judged on the failures it is meant to prevent",
 detail_p="Each plan sheet compares failures per year on the modes the plan covers, before and after it started. The asset's other modes act as a control group, so a drop in activity does not pass for a plan effect.",
 detail_points=[
  ("Two criteria:", "60% for the drop in failures on the covered modes, corrected by the control group, and 40% for the MTBF measured after the plan against the FMECA target, taken from the action's revised occurrence rating. Weights and thresholds are set in the settings, where the formulas are explained."),
  ("Comparable windows:", "up to 12 months on each side, of equal length, leaving out the plan's first cycle (90 days at most). Results are given in failures per year, then as MTBF."),
  ("No hasty verdict:", "with fewer than 3 failures before the plan, less than 6 months after, over a third of failures with no mode, or a fragile result, the plan is marked inconclusive, with the reason shown."),
 ],
 feats_h2="What you do from the FMECA",
 feats=[
  ("Plan", "A plan tied to the mode", "A plan action links the failure mode to a routine, with its frequency. The routine's versions are kept."),
  ("Stock", "Minimum stock adjusted", "From the mode, adjust the minimum quantity of spare parts according to criticality. The decision then goes back to your CMMS."),
  ("Tracking", "The plan sheet", "Draft, active or archived status, frequency per routine, targeted assets and components. A change of frequency or routine version becomes a milestone."),
  ("History", "Start date and preventive WOs", "The start date comes from the CMMS, otherwise from the completed action, otherwise from manual entry, and stays editable. Preventive work orders are linked to a routine, by import or by hand."),
  ("Effectiveness", "A score out of 100", "Effective from 70, to watch from 40 to 69, ineffective under 40, or inconclusive with its reason. Reliability is given in words: solid result or fragile result."),
  ("Prioritization", "When the plan fails, the asset moves up", "In the prioritization view, an effective or inconclusive plan keeps its coverage bonus, a plan to watch keeps half. An ineffective plan loses it, with a small penalty, so its asset moves up."),
 ],
 data_h2="The plan, the parts and the history",
 data_p="The plan and parts come from your CMMS or are entered in the software. Effectiveness is calculated from failures already linked to failure modes.",
 data=[
  ("Maintenance plan", "Routines and their versions, frequencies, status, targeted assets and components", 'imp'),
  ("Plan start date", "Imported from the CMMS, otherwise the completed action date, otherwise entered; always editable", 'imp'),
  ("Preventive WOs", "Work orders linked to a plan routine", 'imp'),
  ("Spare parts", "Parts tied to the mode and their minimum quantity", 'imp'),
  ("FMECA actions", "Type, dated status, revised rating and targeted MTBF", 'inp'),
  ("Linked failures", "Detection date, asset and failure mode", 'imp'),
  ("Effectiveness score", "Calculated from failures before and after the plan started", 'calc'),
 ],
 flow_in=('amdec', "The failure modes to deal with, with their criticality and any flagged MTBF gap."),
 flow_self="The plan and minimum stock adjusted from each mode, and the measured effectiveness of each plan.",
 flow_out=('cmms', "Plan and minimum stock decisions, which go back to your CMMS."),
 faq=[
  ("How does the score avoid false successes?", "The asset's uncovered modes act as a control group, or failing that those of neighbouring assets. If every failure drops, for example because the asset ran less, the drop is not credited to the plan. And a fragile result is never shown as effective."),
  ("What about a new asset with no history?", "With no failures before the plan, there is no drop to measure. The plan is then judged on the FMECA target alone: a new compressor with a measured MTBF of 9 months, against 24 targeted, falls short."),
  ("What about failures with no failure mode?", "The plan sheet shows how many there are, with a link to those failures in the history. When over a third of failures have no mode, the plan is marked inconclusive."),
  ("Can two plans cover the same mode?", "Yes. The mode is then marked \"shared with…\" on each plan sheet, and the per-mode breakdown gives its failures before and after."),
 ],
 read=[("Read the article: minimum spare parts stock by criticality", 'minimum-spare-parts-stock')],
 cta_h2="See whether your plans deliver",
 cta_p="In 30 minutes, we show you actions from the FMECA and plan effectiveness on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
 mock=dict(
  title="Bearing wear", tag="Sample data",
  stats=(("Asset", "Pump P-104"), ("RPN", "24"), ("Residual risk", "B")),
  acts="Actions tied to the mode", acts_n="2",
  plan=dict(kind="Preventive plan", name="Bearing lubrication", ver="v2", status="Active",
            meta=("Every 3 months", "Completed 3 Jun 2025"), target="Target: MTBF 24 to 60 months",
            eff="Effectiveness", chip="Effective · 84/100", rel="solid result"),
  stock=dict(kind="Minimum stock", name="Bearing 6309", qty=("Min. qty", "1", "2"),
             meta="Minimum quantity adjusted to criticality"),
  foot="Decisions ready for the CMMS",
  aria="Sample action panel for bearing wear on pump P-104, RPN 24 and residual risk B: a bearing lubrication routine every 3 months, active plan, rated effective with a score of 84 out of 100, and minimum bearing stock raised from 1 to 2.",
  ef_title="Plan effectiveness",
  ef_plan="Bearing lubrication · Pump P-104", ef_start="Started 3 Jun 2025 · completed action date",
  ef_score="84", ef_of="/100", ef_status="Effective", ef_rel="solid result",
  ef_scale=(("Ineffective", "under 40", 40), ("To watch", "40 to 69", 30), ("Effective", "70 and up", 30)),
  ef_chart="Failures per year", ef_win=("12 months before", "12 months after", "first cycle left out"),
  ef_rows=(("Covered modes", "bearing wear", 4.0, 0.0), ("Control group", "the pump's other modes", 3.0, 4.0)),
  ef_dec=".", ef_before="Before", ef_after="After",
  ef_foot="Score = 60% drop corrected by the control group + 40% MTBF against the FMECA target (24 months)",
  ef_aria="Effectiveness of the bearing lubrication plan on pump P-104: on the covered mode, bearing wear, failures fall from 4 to 0 per year, while the control group, the pump's other modes, goes from 3 to 4. Score 84 out of 100, effective, solid result. 12-month windows before and after, first cycle left out.",
 ),
)

CSS = r"""
/* module 03: a failure mode's action panel (hero) and the plan effectiveness block (detail) */
.m-actions .ac-mode{display:grid;grid-template-columns:repeat(3,auto);justify-content:space-between;gap:12px;padding:10px 12px;border-radius:8px;background:var(--raised)}
.m-actions .ac-mode > span{min-width:0;display:flex;flex-direction:column;gap:1px}
.m-actions .ac-mode em{font-style:normal;font-family:var(--mono);font-size:11px;letter-spacing:.04em;color:var(--muted)}
.m-actions .ac-mode b{font-size:15px;font-weight:600;white-space:nowrap}
.m-actions .ac-mode .n b{font-family:var(--mono);font-variant-numeric:tabular-nums}
.m-actions .ac-lh{display:flex;justify-content:space-between;gap:12px;margin:16px 2px 8px;font-family:var(--mono);font-size:11.5px;letter-spacing:.06em;color:var(--muted)}
.m-actions .ac-act{display:grid;grid-template-columns:38px minmax(0,1fr);gap:12px;padding:12px;border:1px solid var(--line);border-radius:10px;background:var(--surface)}
.m-actions .ac-act + .ac-act{margin-top:8px}
.m-actions .ac-ic{width:38px;height:38px;border-radius:9px;display:grid;place-items:center;background:var(--raised);color:var(--fg2)}
.m-actions .ac-ic svg{width:20px;height:20px}
.m-actions .ac-b{min-width:0;display:flex;flex-direction:column;gap:3px}
.m-actions .ac-kind{display:flex;justify-content:space-between;align-items:center;gap:8px;font-family:var(--mono);font-size:11.5px;letter-spacing:.06em;color:var(--muted)}
.m-actions .ac-top{display:flex;align-items:center;flex-wrap:wrap;gap:4px 8px;font-size:14.5px}
.m-actions .ac-top > b{font-weight:600}
.m-actions .ac-top code{font-family:var(--mono);font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:4px;padding:0 5px}
.m-actions .ac-st{font-family:var(--mono);font-size:11.5px;color:var(--fg2);border:1px solid var(--fg2);border-radius:999px;padding:1px 9px;white-space:nowrap}
.m-actions .ac-st::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--fg2);margin-right:6px;vertical-align:1px}
.m-actions .ac-meta{display:flex;flex-wrap:wrap;gap:2px 14px;font-size:13px;color:var(--muted)}
.m-actions .ac-meta span + span::before{content:"";display:inline-block;width:3px;height:3px;border-radius:50%;background:currentColor;margin:0 10px 0 -8px;vertical-align:3px;opacity:.7}
.m-actions .ac-eff{display:flex;align-items:center;flex-wrap:wrap;gap:6px 10px;margin-top:8px;padding-top:9px;border-top:1px dashed var(--line);font-size:13px}
.m-actions .ac-eff .l{color:var(--muted)}
.m-actions .ac-eff .r{color:var(--fg2);font-style:italic}
.m-actions .ac-qty{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-family:var(--mono);font-size:13.5px;font-variant-numeric:tabular-nums;white-space:nowrap}
.m-actions .ac-qty .l{font-family:var(--sans);font-size:12.5px;color:var(--muted);margin-right:2px}
.m-actions .ac-qty s{color:var(--muted);text-decoration:none}
.m-actions .ac-qty i{font-style:normal;color:var(--muted)}
.m-actions .ac-qty b{background:var(--gold);color:var(--on-gold);border-radius:5px;padding:0 6px;font-weight:600}
.m-actions .ac-foot{display:flex;align-items:center;gap:10px;margin-top:14px;padding-top:12px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
.m-actions .ac-foot svg{flex:none;width:18px;height:18px;color:var(--fg2)}

.m-actions .ae-sub{display:flex;flex-direction:column;gap:2px;margin:-6px 0 16px}
.m-actions .ae-sub b{font-size:14.5px;font-weight:600}
.m-actions .ae-sub span{font-size:13px;color:var(--muted)}
.m-actions .ae-score{display:flex;align-items:center;flex-wrap:wrap;gap:8px 16px}
.m-actions .ae-n{display:flex;align-items:baseline;gap:2px;line-height:1}
.m-actions .ae-n b{font-size:46px;font-weight:600;letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.m-actions .ae-n span{font-family:var(--mono);font-size:15px;color:var(--muted)}
.m-actions .ae-v{display:flex;align-items:center;flex-wrap:wrap;gap:6px 10px}
.m-actions .ae-chip{display:inline-flex;align-items:center;gap:6px;background:var(--gold);color:var(--on-gold);border-radius:999px;padding:3px 11px;font-size:13.5px;font-weight:600}
.m-actions .ae-chip svg{width:14px;height:14px}
.m-actions .ae-rel{font-size:13.5px;color:var(--fg2);font-style:italic}
.m-actions .ae-scale{margin-top:14px}
.m-actions .ae-bar{position:relative;display:flex;gap:3px;height:10px}
.m-actions .ae-bar > span{border-radius:3px;background:var(--raised)}
.m-actions .ae-bar > span.on{background:var(--gold)}
.m-actions .ae-mk{position:absolute;top:-5px;width:4px;height:20px;margin-left:-2px;border-radius:2px;background:var(--fg);box-shadow:0 0 0 2px var(--surface)}
.m-actions .ae-sl{display:flex;gap:3px;margin-top:7px;font-size:12px;line-height:1.3;color:var(--muted)}
.m-actions .ae-sl > span{min-width:0;display:flex;flex-direction:column}
.m-actions .ae-sl em{font-style:normal;font-family:var(--mono);font-size:11.5px}
.m-actions .ae-sl .on{color:var(--fg);font-weight:600}
.m-actions .ae-ch{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:2px 12px;margin-top:20px;padding-top:16px;border-top:1px solid var(--line)}
.m-actions .ae-ch b{font-size:14px;font-weight:600}
.m-actions .ae-ch > span{font-family:var(--mono);font-size:11.5px;color:var(--muted)}
.m-actions .ae-ch > span span{white-space:nowrap}
.m-actions .ae-row{margin-top:12px}
.m-actions .ae-rh{display:flex;justify-content:space-between;align-items:baseline;gap:4px 12px;font-size:13.5px}
.m-actions .ae-rh > span{min-width:0}
.m-actions .ae-rh > span em{font-style:normal;color:var(--muted)}
.m-actions .ae-rh code{flex:none;font-family:var(--mono);font-size:13px;color:var(--fg);font-variant-numeric:tabular-nums}
/* plot: values 0 to 5 per year, inset by 8px so dots at 0 and 5 stay inside the card */
.m-actions .ae-tr,.m-actions .ae-ax{position:relative;margin-inline:8px}
.m-actions .ae-tr{height:24px;margin-top:4px;background:linear-gradient(90deg,var(--line) 1px,transparent 1px) 0 0/20% 100% repeat-x;box-shadow:inset -1px 0 0 var(--line)}
.m-actions .ae-tr::before{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:var(--line)}
.m-actions .ae-ln{position:absolute;top:50%;height:2px;margin-top:-1px;background:var(--fg2);border-radius:1px}
.m-actions .ae-ln::after{content:"";position:absolute;top:50%;width:7px;height:7px;margin-top:-4.5px;border-top:2px solid var(--fg2);border-left:2px solid var(--fg2)}
.m-actions .ae-ln.l{transform-origin:right center}.m-actions .ae-ln.l::after{left:10px;transform:rotate(-45deg)}
.m-actions .ae-ln.r{transform-origin:left center}.m-actions .ae-ln.r::after{right:10px;transform:rotate(135deg)}
.m-actions .ae-d{position:absolute;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;z-index:1}
.m-actions .ae-d.b{background:var(--surface);border:2px solid var(--muted)}
.m-actions .ae-d.a{background:var(--action);box-shadow:0 0 0 2px var(--surface)}
.m-actions .ae-ax{height:18px;margin-top:4px;font-family:var(--mono);font-size:11px;color:var(--muted)}
.m-actions .ae-ax span{position:absolute;top:0;transform:translateX(-50%)}
.m-actions .ae-leg{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:10px;font-size:13px;color:var(--muted)}
.m-actions .ae-leg span{display:inline-flex;align-items:center;gap:7px}
.m-actions .ae-leg i{display:inline-block;width:11px;height:11px;border-radius:50%}
.m-actions .ae-leg i.b{border:2px solid var(--muted)}
.m-actions .ae-leg i.a{background:var(--action)}
.m-actions .ae-foot{margin-top:14px;padding-top:12px;border-top:1px solid var(--line);font-family:var(--mono);font-size:12px;line-height:1.5;color:var(--fg2)}
@media (prefers-reduced-motion: no-preference){
  .m-actions .ac-act{animation:rise .55s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
  .m-actions .ac-qty b{animation:snap .45s 1.65s cubic-bezier(.3,1.6,.5,1) both}
  .m-actions .ac-foot{animation:fade .5s 1.8s ease-out both}
  .io-focus .m-actions .mp-detail.in .ae-mk{animation:ae-slide .9s .2s cubic-bezier(.2,.7,.2,1) both}
  .io-focus .m-actions .mp-detail.in .ae-ln{animation:ae-grow .7s .5s cubic-bezier(.6,0,.2,1) both}
  .io-focus .m-actions .mp-detail.in .ae-d.a{animation:pop .4s 1.1s cubic-bezier(.3,1.6,.5,1) both}
  .io-focus .m-actions .mp-detail.in .ae-chip{animation:snap .45s 1.0s cubic-bezier(.3,1.6,.5,1) both}
}
@keyframes ae-slide{from{left:0}}
@keyframes ae-grow{from{transform:scaleX(0)}}
@media (max-width:640px){
  .m-actions .ac-act{grid-template-columns:32px minmax(0,1fr);gap:10px;padding:10px}
  .m-actions .ac-ic{width:32px;height:32px;border-radius:8px}
  .m-actions .ac-ic svg{width:18px;height:18px}
  .m-actions .ae-n b{font-size:40px}
}
"""

# icons, drawn with currentColor so they follow the theme
_IC_PLAN = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2.5" stroke="currentColor" stroke-width="1.8"/><path d="M3.5 9.5h17M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M9 14.5l2 2 4-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
_IC_STOCK = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3 4 7v10l8 4 8-4V7l-8-4Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="m4 7 8 4 8-4M12 11v10" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
_IC_RET = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20 7v4a4 4 0 0 1-4 4H5m4-4-4 4 4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
_IC_OK = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def hero_mock(L, t):
    m = L['mock']; p = m['plan']; s = m['stock']
    meta = ''.join(f'<span>{t(x)}</span>' for x in p['meta'])
    # first cell is the asset, the next two are numbers (set in mono)
    stats = ''.join(f'<span class="{"n" if k else "a"}"><em>{t(a)}</em><b>{t(b)}</b></span>' for k, (a, b) in enumerate(m['stats']))
    return f'''<div class="mock" role="img" aria-label="{t(m["aria"])}"><div class="mock-h"><b>{t(m["title"])}</b><span>{t(m["tag"])}</span></div>
<div class="ac-mode">{stats}</div>
<div class="ac-lh"><span>{t(m["acts"])}</span><span>{m["acts_n"]}</span></div>
<div class="ac-act" style="--d:850ms"><span class="ac-ic">{_IC_PLAN}</span><div class="ac-b">
<span class="ac-kind"><span>{t(p["kind"])}</span><span class="ac-st">{t(p["status"])}</span></span>
<div class="ac-top"><b>{t(p["name"])}</b><code>{t(p["ver"])}</code></div>
<div class="ac-meta">{meta}</div>
<div class="ac-meta"><span>{t(p["target"])}</span></div>
<div class="ac-eff"><span class="l">{t(p["eff"])}</span><span class="chip">{t(p["chip"])}</span><span class="r">{t(p["rel"])}</span></div>
</div></div>
<div class="ac-act" style="--d:1050ms"><span class="ac-ic">{_IC_STOCK}</span><div class="ac-b">
<span class="ac-kind">{t(s["kind"])}</span>
<div class="ac-top"><b>{t(s["name"])}</b><span class="ac-qty"><span class="l">{t(s["qty"][0])}</span><s>{s["qty"][1]}</s><i>→</i><b>{s["qty"][2]}</b></span></div>
<div class="ac-meta"><span>{t(s["meta"])}</span></div>
</div></div>
<div class="ac-foot">{_IC_RET}<span>{t(m["foot"])}</span></div></div>'''


def detail_visual(L, t):
    m = L['mock']
    pct = lambda v: f'{v / 5 * 100:g}%'          # failures per year, axis from 0 to 5
    num = lambda v: f'{v:.1f}'.replace('.', m['ef_dec'])
    score = int(m['ef_score'])
    # scale: three segments sized by their score range, the one holding the score is filled
    lo = 0; segs = []; labs = []
    for name, rng, w in m['ef_scale']:
        on = lo <= score < lo + w or (lo + w == 100 and score == 100)
        c = ' class="on"' if on else ''
        segs.append(f'<span{c} style="flex:{w}"></span>')
        labs.append(f'<span{c} style="flex:{w}">{t(name)}<em>{t(rng)}</em></span>')
        lo += w
    rows = []
    for name, sub, b, a in m['ef_rows']:
        x0, x1 = min(a, b), max(a, b)
        d = 'l' if a < b else 'r'
        rows.append(f'''<div class="ae-row"><div class="ae-rh"><span>{t(name)} <em>· {t(sub)}</em></span><code>{num(b)} → {num(a)}</code></div>
<div class="ae-tr"><span class="ae-ln {d}" style="left:{pct(x0)};width:{pct(x1 - x0)}"></span><i class="ae-d b" style="left:{pct(b)}"></i><i class="ae-d a" style="left:{pct(a)}"></i></div></div>''')
    ax = ''.join(f'<span style="left:{k * 20}%">{k}</span>' for k in range(6))
    return f'''<div class="mp-vis-h"><b>{t(m["ef_title"])}</b><span>{t(m["tag"])}</span></div>
<div role="img" aria-label="{t(m["ef_aria"])}">
<div class="ae-sub"><b>{t(m["ef_plan"])}</b><span>{t(m["ef_start"])}</span></div>
<div class="ae-score"><div class="ae-n"><b>{m["ef_score"]}</b><span>{m["ef_of"]}</span></div>
<div class="ae-v"><span class="ae-chip">{_IC_OK}{t(m["ef_status"])}</span><span class="ae-rel">{t(m["ef_rel"])}</span></div></div>
<div class="ae-scale"><div class="ae-bar">{''.join(segs)}<i class="ae-mk" style="left:{score}%"></i></div><div class="ae-sl">{''.join(labs)}</div></div>
<div class="ae-ch"><b>{t(m["ef_chart"])}</b><span>{' · '.join(f'<span>{t(w)}</span>' for w in m["ef_win"])}</span></div>
{''.join(rows)}
<div class="ae-ax">{ax}</div>
<div class="ae-leg"><span><i class="b"></i>{t(m["ef_before"])}</span><span><i class="a"></i>{t(m["ef_after"])}</span></div>
<div class="ae-foot">{t(m["ef_foot"])}</div>
</div>'''
