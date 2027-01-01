# -*- coding: utf-8 -*-
"""Article 1 (MKT-09): minimum spare parts stock sized by criticality. Strategy keyword 5.

Blocks: ('h2', id, text) · ('p', text) · ('formula', text) · ('code', text)
        ('table', head, rows, caption, numeric column indexes) · ('ul', [text, ...]) · ('box', id, title, [text, ...], (label, module key))
Inline marks in text: **bold**, [label](module key or https URL).

Worked example (fictional, not the demo fleet): 4 mechanical seals fitted, MTBF 365 d, lead time 42 d.
lambda = 4/365 = 0.01096 /d, mu = lambda x 42 = 0.4603; fill rate with stock S = P(Poisson(mu) <= S-1):
S=1 63.11 %, S=2 92.16 %, S=3 98.84 %, S=4 99.87 %, S=5 99.99 %. Preventive: 2 per quarter x 42 d = 0.93 -> 1.
"""
N = '\u00a0'  # no-break space before % in French

FR = dict(
 slug='stock-minimum-pieces-de-rechange',
 meta_title="Stock minimum de pièces de rechange par la criticité · Summit RMS",
 meta_desc="Calculer le stock minimum d'une pièce de rechange avec ses montages, le MTBF, le délai fournisseur et la criticité : méthode en 4 étapes et formule Excel.",
 eyebrow="Article · Pièces de rechange",
 h1="Stock minimum de pièces de rechange : le dimensionner par la criticité",
 lead="Un stock minimum fixé sur la consommation passée protège mal les pièces critiques : elles cassent rarement, mais arrêtent tout quand elles manquent. La méthode ci-dessous part des modes de défaillance que la pièce couvre, de son délai de réapprovisionnement et de leur criticité. Elle tient en quatre étapes et un tableur.",
 toc="Sommaire",
 body=[
  ('h2', 'consommation', "Pourquoi la consommation passée ne suffit pas"),
  ('p', "La règle la plus courante fixe le stock minimum à la consommation pendant le délai de réapprovisionnement, parfois avec une marge. Elle fonctionne pour les consommables qui sortent chaque semaine. Pour une pièce qui casse trois ou quatre fois par an, elle donne presque toujours 1."),
  ('p', "Prenons quatre pompes qui partagent la même garniture mécanique. Chaque garniture tient en moyenne un an, et le fournisseur livre en six semaines. La consommation moyenne pendant le délai est de 0,46 pièce : la règle donne un minimum de 1. Avec une seule garniture en stock, plus d'une panne sur trois ne trouve pas sa pièce au magasin, et la pompe attend la livraison."),
  ('p', "La bonne question n'est donc pas combien on en consomme en moyenne, mais quelle est la probabilité qu'une pièce manque quand l'équipement tombe en panne. Et le risque acceptable n'est pas le même pour une pompe doublée que pour celle qui arrête la ligne."),

  ('h2', 'etape-1', "Étape 1 : partir des modes de défaillance que la pièce couvre"),
  ('p', "Une référence n'a pas de criticité propre : ce sont les modes de défaillance qu'elle répare qui en ont une. Pour chaque référence, listez les équipements où elle est montée, la quantité montée sur chacun et le mode de défaillance qui la consomme : fuite de garniture, usure de roulement, rupture de courroie."),
  ('p', "La criticité de ces modes vient de votre [AMDEC maintenance](amdec) : gravité de l'arrêt, fréquence, détection. Si la même pièce sert des équipements de criticités différentes, retenez la plus haute, sauf si une partie du stock peut être réservée aux équipements critiques."),

  ('h2', 'etape-2', "Étape 2 : estimer le taux de consommation"),
  ('p', "Chaque pièce montée casse en moyenne une fois par MTBF du mode qui la consomme. Le taux de consommation de la référence additionne tous ses montages :"),
  ('formula', "λ = Σ quantité montée ÷ MTBF du mode"),
  ('p', "Le [MTBF se mesure](art:mtbf) sur l'historique des pannes rattachées au mode, d'où l'intérêt de [relier chaque ordre de travail à un mode de défaillance](revue). Sans historique, prenez le MTBF estimé dans l'AMDEC : c'est une hypothèse d'ingénieur, à confronter aux pannes dès qu'elles arrivent."),
  ('p', "Pour les quatre garnitures : λ = 4 ÷ 365 jours, soit 0,011 par jour, ou 4 pannes par an."),

  ('h2', 'etape-3', "Étape 3 : calculer la probabilité d'avoir la pièce"),
  ('p', "Tant qu'une pièce commandée n'est pas livrée, seul le stock couvre les pannes. Le nombre de pannes pendant le délai de réapprovisionnement suit une loi de Poisson, de moyenne :"),
  ('formula', "μ = λ × délai de réapprovisionnement"),
  ('p', "Avec un stock de S pièces et une commande passée à chaque sortie, une panne trouve sa pièce tant que moins de S pièces sont en commande. La part des pannes servies sur étagère, le taux de service, est donc la probabilité d'avoir au plus S − 1 pannes pendant le délai. Dans un tableur :"),
  ('code', "=LOI.POISSON.N(S-1; μ; VRAI)"),
  ('p', "Pour les garnitures, μ = 0,011 × 42 jours = 0,46. Le taux de service monte vite avec les premières pièces, puis de moins en moins :"),
  ('table', ["Stock minimum", "Pannes servies sur étagère"],
   [["1", "63,1" + N + "%"], ["2", "92,2" + N + "%"], ["3", "98,8" + N + "%"], ["4", "99,9" + N + "%"]],
   "Quatre garnitures montées, MTBF de 365 jours, délai de 42 jours.", (1,)),

  ('h2', 'etape-4', "Étape 4 : choisir le taux de service selon la criticité"),
  ('p', "C'est ici que la criticité décide. Fixez un taux de service cible par classe de criticité, avec le magasin et la production, puis retenez le plus petit stock qui l'atteint. Par exemple :"),
  ('table', ["Criticité", "Conséquence d'une rupture", "Taux cible", "Stock"],
   [["A", "Arrêt de la ligne ou risque pour la sécurité", "99" + N + "%", "4"],
    ["B", "Perte de capacité, secours possible", "95" + N + "%", "3"],
    ["C", "Pas d'effet sur la production", "90" + N + "%", "2"]],
   "Stock : pour les quatre garnitures de l'exemple. Seuils donnés à titre d'exemple : chaque site les règle selon le coût d'un arrêt et celui de la pièce immobilisée.", (2, 3)),
  ('p', "Ajoutez enfin la consommation planifiée. Si une gamme préventive utilise la même pièce, le stock doit aussi couvrir ce qu'elle sortira pendant le délai, arrondi à l'unité supérieure : deux garnitures remplacées par trimestre et 42 jours de délai, c'est une pièce de plus."),
  ('p', "Avec la règle de la consommation, le stock était de 1. Par la criticité, il va de 2 à 4 selon ce que la pompe arrête : le calcul ne remplace pas la décision, il lui donne un chiffre."),

  ('h2', 'jugement', "Les cas qui demandent un jugement"),
  ('ul', [
   "**Une pièce chère au délai long.** Comparez le coût d'un arrêt pendant le délai à celui de la pièce immobilisée. Une broche d'échange à plusieurs dizaines de milliers d'euros se décide au cas par cas, pas avec un taux.",
   "**Aucun historique.** Partez du MTBF de l'AMDEC et revoyez le minimum dès que les premières pannes sont rattachées au mode.",
   "**Un délai qui change.** Le stock suit le délai : un fournisseur qui passe de trois à six semaines double la demande pendant le délai. Recalculez.",
   "**Une pièce réparable.** Le délai à retenir est celui de la réparation, transport compris.",
  ]),

  ('box', 'summit-rms', "Avec Summit RMS", [
   "Summit RMS fait ce travail pour chaque référence. Il additionne les montages de la pièce sur tous les équipements, avec le MTBF de chaque montage ou celui de la référence, et prend le délai de chaque fournisseur. Pour chaque niveau de stock, il affiche la confiance atteinte, surligne le premier qui atteint votre objectif et ajoute le stock préventif des gammes liées.",
   "Le lien avec l'AMDEC est direct : le MTBF retenu pour un mode de défaillance alimente les pièces qui le réparent. Vous réglez l'objectif avec le magasin, la décision et sa raison restent les vôtres, puis elle repart vers votre GMAO. Chaque donnée se saisit à la main si votre GMAO ne la fournit pas.",
   "Son indice de confiance suit une hypothèse plus prudente que le calcul simple ci-dessus : il peut recommander une pièce de plus.",
  ], ("Découvrir les actions depuis l'AMDEC", 'actions')),
 ],
 faq_h2="Questions fréquentes",
 faq=[
  ("Stock minimum ou stock de sécurité : quelle différence ?",
   "Pour un article consommé régulièrement, le stock minimum est la consommation pendant le délai, plus un stock de sécurité contre les écarts. Pour une pièce qui casse rarement, la consommation moyenne pendant le délai est proche de zéro : presque tout le minimum est une sécurité, et il se calcule directement sur la probabilité des pannes."),
  ("Que faire quand la pièce n'a aucun historique de panne ?",
   "Prenez le MTBF estimé dans l'AMDEC maintenance, ou celui du fabricant, et notez que c'est une hypothèse. Dès que des pannes sont rattachées au mode, le MTBF mesuré prend le relais et le minimum se revoit."),
  ("Faut-il viser 100 % pour les pièces critiques ?",
   "Non : aucun stock fini ne l'atteint, et chaque point au-delà de 99 % coûte de plus en plus de pièces. Pour les garnitures, passer de 98,8 % à 99,9 % demande une pièce de plus. Au-delà, mieux vaut raccourcir le délai ou réduire le risque de panne par le plan de maintenance."),
 ],
 cta_h2="Dimensionnez vos stocks sur vos propres modes de défaillance",
 cta_p="En 30 minutes, nous vous montrons le chemin de l'AMDEC au stock minimum sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
)

EN = dict(
 slug='minimum-spare-parts-stock',
 meta_title="Minimum spare parts stock by criticality · Summit RMS",
 meta_desc="Calculate the minimum stock of a spare part from its fittings, the MTBF, the supplier lead time and criticality: a four-step method and an Excel formula.",
 eyebrow="Article · Spare parts",
 h1="Minimum spare parts stock: sizing it by criticality",
 lead="A minimum stock set on past usage protects critical parts poorly: they rarely break, but they stop everything when they are missing. The method below starts from the failure modes the part covers, its replenishment lead time and their criticality. It takes four steps and a spreadsheet.",
 toc="Contents",
 body=[
  ('h2', 'usage', "Why past usage is not enough"),
  ('p', "The most common rule sets the minimum stock at the usage during the replenishment lead time, sometimes with a margin. It works for consumables that go out every week. For a part that breaks three or four times a year, it nearly always gives 1."),
  ('p', "Take four pumps that share the same mechanical seal. Each seal lasts a year on average, and the supplier delivers in six weeks. Average usage during the lead time is 0.46 parts: the rule gives a minimum of 1. With a single seal in stock, more than one failure in three finds no part in the store, and the pump waits for the delivery."),
  ('p', "So the right question is not how many you use on average, but how likely a part is to be missing when the asset fails. And the acceptable risk is not the same for a duplicated pump as for the one that stops the line."),

  ('h2', 'step-1', "Step 1: start from the failure modes the part covers"),
  ('p', "A part number has no criticality of its own: the failure modes it repairs do. For each part number, list the assets it is fitted on, the quantity fitted on each, and the failure mode that uses it: seal leak, bearing wear, belt break."),
  ('p', "The criticality of those modes comes from your [maintenance FMECA](amdec): severity of the stop, frequency, detection. If the same part serves assets of different criticality, take the highest, unless part of the stock can be reserved for the critical assets."),

  ('h2', 'step-2', "Step 2: estimate the usage rate"),
  ('p', "Each fitted part breaks on average once per MTBF of the mode that uses it. The part number's usage rate adds up all its fittings:"),
  ('formula', "λ = Σ quantity fitted ÷ MTBF of the mode"),
  ('p', "The [MTBF is measured](art:mtbf) on the history of failures linked to the mode, which is why [linking each work order to a failure mode](revue) matters. With no history, take the MTBF estimated in the FMECA: it is an engineering assumption, to be checked against failures as soon as they come."),
  ('p', "For the four seals: λ = 4 ÷ 365 days, that is 0.011 a day, or 4 failures a year."),

  ('h2', 'step-3', "Step 3: calculate the chance of having the part"),
  ('p', "Until an ordered part is delivered, only the stock covers failures. The number of failures during the replenishment lead time follows a Poisson distribution, with a mean of:"),
  ('formula', "μ = λ × replenishment lead time"),
  ('p', "With a stock of S parts and an order placed at each issue, a failure finds its part as long as fewer than S parts are on order. The share of failures served from the shelf, the fill rate, is therefore the probability of at most S − 1 failures during the lead time. In a spreadsheet:"),
  ('code', "=POISSON.DIST(S-1, μ, TRUE)"),
  ('p', "For the seals, μ = 0.011 × 42 days = 0.46. The fill rate rises fast with the first parts, then less and less:"),
  ('table', ["Minimum stock", "Failures served from the shelf"],
   [["1", "63.1%"], ["2", "92.2%"], ["3", "98.8%"], ["4", "99.9%"]],
   "Four seals fitted, MTBF of 365 days, lead time of 42 days.", (1,)),

  ('h2', 'step-4', "Step 4: choose the fill rate by criticality"),
  ('p', "This is where criticality decides. Set a target fill rate for each criticality class, with the stores and production, then keep the smallest stock that reaches it. For example:"),
  ('table', ["Criticality", "Consequence of a stock-out", "Target", "Stock"],
   [["A", "Line stop or safety risk", "99%", "4"],
    ["B", "Lost capacity, backup possible", "95%", "3"],
    ["C", "No effect on production", "90%", "2"]],
   "Stock: for the four seals of the example. Thresholds given as an example: each site sets them from the cost of a stop and the cost of the part sitting on the shelf.", (2, 3)),
  ('p', "Finally, add planned usage. If a preventive routine uses the same part, the stock must also cover what it will take during the lead time, rounded up: two seals replaced per quarter and a 42-day lead time make one more part."),
  ('p', "With the usage rule, the stock was 1. By criticality, it ranges from 2 to 4 depending on what the pump stops: the calculation does not replace the decision, it gives it a number."),

  ('h2', 'judgement', "Cases that need judgement"),
  ('ul', [
   "**An expensive part with a long lead time.** Compare the cost of a stop during the lead time with the cost of the part on the shelf. An exchange spindle worth tens of thousands of euros is decided case by case, not with a rate.",
   "**No history.** Start from the FMECA's MTBF and review the minimum as soon as the first failures are linked to the mode.",
   "**A lead time that changes.** The stock follows the lead time: a supplier going from three to six weeks doubles the demand during the lead time. Recalculate.",
   "**A repairable part.** The lead time to use is the repair time, transport included.",
  ]),

  ('box', 'summit-rms', "With Summit RMS", [
   "Summit RMS does this work for each part number. It adds up the part's fittings on every asset, with each fitting's MTBF or the part number's, and takes each supplier's lead time. For each stock level, it shows the confidence reached, highlights the first one that meets your target and adds the preventive stock of the linked routines.",
   "The link with the FMECA is direct: the MTBF kept for a failure mode feeds the parts that repair it. You set the target with the stores, the decision and its reason stay yours, then it goes back to your CMMS. Every data item can be entered by hand if your CMMS doesn't provide it.",
   "Its confidence index follows a more cautious assumption than the simple calculation above: it may recommend one more part.",
  ], ("See actions from the FMECA", 'actions')),
 ],
 faq_h2="FAQ",
 faq=[
  ("Minimum stock or safety stock: what is the difference?",
   "For an item used regularly, the minimum stock is the usage during the lead time, plus a safety stock against variations. For a part that rarely breaks, average usage during the lead time is close to zero: nearly all of the minimum is safety, and it is calculated directly on the probability of failures."),
  ("What if the part has no failure history?",
   "Take the MTBF estimated in the maintenance FMECA, or the manufacturer's, and note that it is an assumption. As soon as failures are linked to the mode, the measured MTBF takes over and the minimum is reviewed."),
  ("Should critical parts aim for 100%?",
   "No: no finite stock reaches it, and each point above 99% costs more and more parts. For the seals, going from 98.8% to 99.9% takes one more part. Beyond that, it is better to shorten the lead time or reduce the failure risk through the maintenance plan."),
 ],
 cta_h2="Size your stock on your own failure modes",
 cta_p="In 30 minutes, we show you the path from the FMECA to a part's minimum stock on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
)
