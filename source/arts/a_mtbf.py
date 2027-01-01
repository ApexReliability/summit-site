# -*- coding: utf-8 -*-
"""Article: calculating MTBF and MTTR with a worked example. Strategy keyword 7.

Worked example (fictional): one compressor, 90 days = 2,160 h, 5 failures. Stops 6+3+14+5+2 = 30 h, repairs 2+1.5+4+2.5+2 = 12 h.
MTBF = (2160-30)/5 = 426 h = 17.75 d. MTTR = 12/5 = 2.4 h. Mean stop 6 h. Availability = 1 - 30/2160 = 98.61 %,
equal to 426/(426+6); with the 2.4 h repair time it would read 99.44 %.
90 % range (time-terminated test, constant failure rate): lower = 2n/chi2(0.95; 2n+2), upper = 2n/chi2(0.05; 2n), times the MTBF.
n=1 0.21-19.5, 3 0.39-3.67, 5 0.48-2.54, 10 0.59-1.84, 20 0.69-1.51; compressor: 203 to 1,081 h.
Same multipliers as the NIST/SEMATECH handbook, section 8.4.5.1. No failure over T: MTBF > T/3 at 95 %.
Product claims: the reliability indicators module page.
"""
N = '\u00a0'

FR = dict(
 slug='calcul-mtbf-mttr',
 meta_title="Calcul du MTBF et du MTTR, exemple chiffré · Summit RMS",
 meta_desc="Calculer le MTBF et le MTTR d'un équipement : formules, exemple complet, erreurs courantes et formule Excel pour juger un MTBF sur peu de pannes.",
 eyebrow="Article · Indicateurs",
 h1="Calcul du MTBF et du MTTR : la méthode, avec un exemple chiffré",
 lead="Le MTBF dit combien de temps un équipement tourne entre deux pannes, le MTTR combien de temps prend sa réparation. Deux divisions suffisent. Ce qui fausse le résultat est ailleurs : ce que l'on compte comme panne, la période retenue et le nombre de pannes derrière le chiffre.",
 toc="Sommaire",
 body=[
  ('h2', 'formules', "Les formules"),
  ('p', "Le MTBF (Mean Time Between Failures) est le temps moyen de bon fonctionnement entre deux pannes :"),
  ('formula', "MTBF = (temps observé − temps d'arrêt) ÷ nombre de pannes"),
  ('p', "Le MTTR (Mean Time To Repair) est le temps moyen de réparation :"),
  ('formula', "MTTR = temps de réparation total ÷ nombre de réparations"),
  ('p', "La disponibilité est la part du temps où l'équipement peut produire :"),
  ('formula', "Disponibilité = 1 − temps d'arrêt ÷ temps observé"),

  ('h2', 'exemple', "L'exemple : un compresseur suivi pendant 90 jours"),
  ('p', "Ce compresseur tourne jour et nuit, soit 90 × 24 = 2 160 heures observées. Il est tombé en panne cinq fois :"),
  ('table', ["Panne", "Arrêt", "Réparation"],
   [["1", "6" + N + "h", "2" + N + "h"], ["2", "3" + N + "h", "1,5" + N + "h"], ["3", "14" + N + "h", "4" + N + "h"],
    ["4", "5" + N + "h", "2,5" + N + "h"], ["5", "2" + N + "h", "2" + N + "h"], ["Total", "30" + N + "h", "12" + N + "h"]],
   "Exemple fictif. L'arrêt va de la panne au redémarrage, la réparation est le temps de l'intervention.", (1, 2)),
  ('ul', [
   "**MTBF** = (2 160 − 30) ÷ 5 = 426 heures, soit un peu moins de 18 jours.",
   "**MTTR** = 12 ÷ 5 = 2,4 heures.",
   "**Disponibilité** = 1 − 30 ÷ 2 160 = 98,6 %.",
  ]),

  ('h2', 'arret', "Temps d'arrêt ou temps de réparation : ne pas les confondre"),
  ('p', "Le compresseur est arrêté 6 heures en moyenne, pour 2,4 heures de réparation. Les 3,6 heures restantes sont de l'attente : constater la panne, trouver un technicien, aller chercher la pièce. Réparer plus vite ne toucherait donc pas à plus de la moitié de l'arrêt : cette part dépend de l'organisation et du [stock minimum de pièces](art:stock)."),
  ('p', "Certains sites mesurent le MTTR de la panne au redémarrage, d'autres la seule intervention. Les deux choix se défendent, à condition de l'écrire et de s'y tenir. La formule répandue MTBF ÷ (MTBF + MTTR) ne donne la disponibilité réelle que dans le premier cas. Avec les 2,4 heures de réparation, elle afficherait 99,4 % au lieu de 98,6 %."),

  ('h2', 'perimetre', "Trois choix à fixer avant de calculer"),
  ('ul', [
   "**Le niveau.** Un équipement, un de ses composants ou toute une ligne. Une panne de composant compte pour l'équipement qui le porte.",
   "**Le temps.** Heures calendaires ou heures de marche. Pour un équipement qui tourne 8 heures par jour, le résultat change d'un facteur 3.",
   "**La panne.** Une perte de fonction non planifiée. Un arrêt pour préventif, un réglage ou une amélioration n'en est pas une.",
  ]),
  ('p', "Aucun de ces choix n'est le bon partout. Mais deux MTBF ne se comparent que si les trois sont identiques."),

  ('h2', 'erreurs', "Les erreurs qui faussent le résultat"),
  ('ul', [
   "**Compter tous les ordres de travail.** Le préventif et les améliorations gonflent le nombre de pannes et font chuter le MTBF.",
   "**Mélanger les niveaux.** Douze pompes et 24 pannes dans l'année, c'est un MTBF d'environ 180 jours par pompe, et une panne tous les 15 jours pour l'atelier. Les deux sont justes, mais ne disent pas la même chose.",
   "**Faire la moyenne des MTBF.** Une pompe a eu une panne dans l'année, sa voisine neuf. La moyenne de leurs MTBF donne 203 jours. Le calcul correct, temps total sur pannes totales, donne 73 jours.",
   "**Oublier les équipements sans panne.** Leur temps de fonctionnement compte aussi dans le MTBF d'une famille.",
  ]),

  ('h2', 'solidite', "Que vaut un MTBF calculé sur peu de pannes ?"),
  ('p', "Cinq pannes en 90 jours auraient pu être trois, ou huit, sans que le compresseur soit différent. Le tableau donne la plage où se trouve probablement le vrai MTBF, à 90 % de confiance. Multipliez votre résultat par les deux coefficients :"),
  ('table', ["Pannes", "Borne basse", "Borne haute"],
   [["1", "×" + N + "0,21", "×" + N + "19,5"], ["3", "×" + N + "0,39", "×" + N + "3,67"], ["5", "×" + N + "0,48", "×" + N + "2,54"],
    ["10", "×" + N + "0,59", "×" + N + "1,84"], ["20", "×" + N + "0,69", "×" + N + "1,51"]],
   "Plage à 90 %, pour un taux de panne supposé constant sur la période.", (1, 2)),
  ('p', "Pour le compresseur, 426 heures veut dire entre 200 et 1 080 heures environ. Un MTBF qui passe de 426 à 500 heures le trimestre suivant ne prouve donc rien. Pour un autre nombre de pannes n, dans Excel :"),
  ('code', "Borne basse\n=2*n/LOI.KHIDEUX.INVERSE(0,95;2*n+2)\n\nBorne haute\n=2*n/LOI.KHIDEUX.INVERSE(0,05;2*n)"),
  ('p', "Le [manuel statistique du NIST](https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm) détaille cette méthode. En pratique, n'agissez pas sur un MTBF calculé avec moins de trois pannes, et suivez plutôt le nombre de pannes par an quand elles sont rares."),

  ('h2', 'mode', "Aller plus loin : le MTBF par mode de défaillance"),
  ('p', "Le MTBF du compresseur dit qu'il tombe en panne tous les 18 jours. Il ne dit pas quoi faire. Si trois pannes sur cinq viennent du clapet de refoulement, c'est le MTBF de ce mode qui compte, et c'est lui qui se compare à l'occurrence notée dans l'AMDEC. L'article sur la [mise à jour de l'AMDEC à partir des ordres de travail](art:amdec) décrit cette étape."),

  ('box', 'summit-rms', "Avec Summit RMS", [
   "Summit RMS calcule le MTBF et le MTTR de chaque équipement à partir de vos ordres de travail : temps d'arrêt déduit pour le MTBF, durée des ordres de travail correctifs pour le MTTR. Une panne saisie sur un composant compte pour son équipement parent. Vous choisissez ensuite le périmètre : tout le parc, une branche ou un groupe.",
   "Le MTBF est aussi mesuré par mode de défaillance et comparé à celui de l'AMDEC. Sous 3 pannes, il s'affiche en retrait. Chaque champ peut venir de votre GMAO ou se saisir à la main.",
  ], ("Découvrir les indicateurs de fiabilité", 'kpi')),
 ],
 faq_h2="Questions fréquentes",
 faq=[
  ("Quelle différence entre MTBF et MTTF ?",
   "Le MTBF s'applique à ce qui se répare, comme une pompe ou un convoyeur. Le MTTF (Mean Time To Failure) s'applique à ce qui se remplace, comme un roulement ou une lampe : c'est sa durée de vie moyenne."),
  ("Comment calculer le MTBF sans aucune panne ?",
   "La division est impossible. Vous pouvez seulement dire que le MTBF dépasse probablement le tiers du temps observé : un an sans panne indique un MTBF d'au moins quatre mois, à 95 % de confiance. Le nombre de pannes par an, ici zéro, se lit plus facilement."),
  ("Qu'est-ce qu'un bon MTBF ?",
   "Il n'y a pas de valeur universelle : tout dépend de l'équipement, de son usage et du coût d'un arrêt. Comparez un équipement à lui-même dans le temps, ou à des équipements identiques suivis avec les mêmes règles."),
 ],
 cta_h2="Lisez le MTBF de vos équipements, mode par mode",
 cta_p="En 30 minutes, nous vous montrons les indicateurs de fiabilité sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
)

EN = dict(
 slug='calculate-mtbf-mttr',
 meta_title="How to calculate MTBF and MTTR, with example · Summit RMS",
 meta_desc="Calculate the MTBF and MTTR of an asset: formulas, a full worked example, common mistakes and an Excel formula to judge an MTBF on few failures.",
 eyebrow="Article · Indicators",
 h1="How to calculate MTBF and MTTR, with a worked example",
 lead="MTBF says how long an asset runs between two failures, MTTR how long its repair takes. Two divisions are enough. What distorts the result lies elsewhere: what you count as a failure, the period you choose and the number of failures behind the figure.",
 toc="Contents",
 body=[
  ('h2', 'formulas', "The formulas"),
  ('p', "MTBF (Mean Time Between Failures) is the average running time between two failures:"),
  ('formula', "MTBF = (time observed − downtime) ÷ number of failures"),
  ('p', "MTTR (Mean Time To Repair) is the average repair time:"),
  ('formula', "MTTR = total repair time ÷ number of repairs"),
  ('p', "Availability is the share of time the asset is able to produce:"),
  ('formula', "Availability = 1 − downtime ÷ time observed"),

  ('h2', 'example', "The example: a compressor watched for 90 days"),
  ('p', "This compressor runs day and night, so 90 × 24 = 2,160 hours observed. It failed five times:"),
  ('table', ["Failure", "Downtime", "Repair"],
   [["1", "6 h", "2 h"], ["2", "3 h", "1.5 h"], ["3", "14 h", "4 h"], ["4", "5 h", "2.5 h"], ["5", "2 h", "2 h"], ["Total", "30 h", "12 h"]],
   "Fictional example. Downtime runs from the failure to the restart, repair is the time spent on the job.", (1, 2)),
  ('ul', [
   "**MTBF** = (2,160 − 30) ÷ 5 = 426 hours, just under 18 days.",
   "**MTTR** = 12 ÷ 5 = 2.4 hours.",
   "**Availability** = 1 − 30 ÷ 2,160 = 98.6%.",
  ]),

  ('h2', 'downtime', "Downtime or repair time: don't mix them up"),
  ('p', "The compressor is down for 6 hours on average, for 2.4 hours of repair. The other 3.6 hours are waiting: noticing the failure, finding a technician, fetching the part. So repairing faster would leave more than half of the downtime untouched: that part depends on how work is organized and on the [minimum stock of parts](art:stock)."),
  ('p', "Some sites measure MTTR from the failure to the restart, others only the repair job. Both choices are defensible, as long as you write yours down and keep to it. The common formula MTBF ÷ (MTBF + MTTR) gives the actual availability only in the first case. With the 2.4 hours of repair, it would show 99.4% instead of 98.6%."),

  ('h2', 'scope', "Three choices to settle before you calculate"),
  ('ul', [
   "**The level.** An asset, one of its components or a whole line. A component failure counts for the asset that carries it.",
   "**The time.** Calendar hours or running hours. For an asset that runs 8 hours a day, the result changes by a factor of 3.",
   "**The failure.** An unplanned loss of function. A stop for preventive work, an adjustment or an improvement is not one.",
  ]),
  ('p', "None of these choices is right everywhere. But two MTBFs can only be compared if all three are the same."),

  ('h2', 'mistakes', "Mistakes that distort the result"),
  ('ul', [
   "**Counting every work order.** Preventive work and improvements inflate the number of failures and bring the MTBF down.",
   "**Mixing levels.** Twelve pumps and 24 failures in a year make an MTBF of about 180 days per pump, and one failure every 15 days for the workshop. Both are right, but they don't say the same thing.",
   "**Averaging MTBFs.** One pump had one failure in the year, the pump next to it had nine. The average of their MTBFs is 203 days. The correct calculation, total time over total failures, gives 73 days.",
   "**Forgetting assets with no failure.** Their running time counts towards the MTBF of a family too.",
  ]),

  ('h2', 'few-failures', "What is an MTBF worth with few failures?"),
  ('p', "Five failures in 90 days could have been three, or eight, with the very same compressor. The table gives the range where the true MTBF probably lies, with 90% confidence. Multiply your result by the two factors:"),
  ('table', ["Failures", "Lower limit", "Upper limit"],
   [["1", "× 0.21", "× 19.5"], ["3", "× 0.39", "× 3.67"], ["5", "× 0.48", "× 2.54"], ["10", "× 0.59", "× 1.84"], ["20", "× 0.69", "× 1.51"]],
   "90% range, assuming a constant failure rate over the period.", (1, 2)),
  ('p', "For the compressor, 426 hours means somewhere between 200 and 1,080 hours. So an MTBF going from 426 to 500 hours the next quarter proves nothing. For another number of failures n, in Excel:"),
  ('code', "Lower limit\n=2*n/CHISQ.INV(0.95,2*n+2)\n\nUpper limit\n=2*n/CHISQ.INV(0.05,2*n)"),
  ('p', "The [NIST statistics handbook](https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm) explains this method. In practice, don't act on an MTBF calculated with fewer than three failures, and follow the number of failures per year instead when they are rare."),

  ('h2', 'mode', "Going further: MTBF by failure mode"),
  ('p', "The compressor's MTBF says it fails every 18 days. It does not say what to do. If three of the five failures come from the discharge valve, the MTBF of that mode is the one that matters, and the one to compare with the occurrence rated in the FMECA. The article on [keeping the FMECA up to date with work orders](art:amdec) describes that step."),

  ('box', 'summit-rms', "With Summit RMS", [
   "Summit RMS calculates the MTBF and MTTR of each asset from your work orders: downtime deducted for MTBF, duration of corrective work orders for MTTR. A failure logged on a component counts for its parent asset. You then choose the scope: the whole fleet, a branch or a group.",
   "MTBF is also measured by failure mode and compared with the one in the FMECA. Below 3 failures, it is shown dimmed. Every field can come from your CMMS or be entered by hand.",
  ], ("See reliability indicators", 'kpi')),
 ],
 faq_h2="FAQ",
 faq=[
  ("What is the difference between MTBF and MTTF?",
   "MTBF applies to things you repair, such as a pump or a conveyor. MTTF (Mean Time To Failure) applies to things you replace, such as a bearing or a lamp: it is their average life."),
  ("How do you calculate MTBF with no failures?",
   "The division is impossible. All you can say is that the MTBF is probably longer than a third of the time observed: a year without a failure points to an MTBF of at least four months, with 95% confidence. The number of failures per year, zero here, is easier to read."),
  ("What is a good MTBF?",
   "There is no universal value: it depends on the asset, how it is used and what a stop costs. Compare an asset with itself over time, or with identical assets followed under the same rules."),
 ],
 cta_h2="Read the MTBF of your assets, mode by mode",
 cta_p="In 30 minutes, we show you reliability indicators on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
)
