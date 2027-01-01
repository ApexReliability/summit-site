# -*- coding: utf-8 -*-
"""Module 01 · Revue des ordres de travail / Work order review. Same shape as mods/m_amdec.py.

Hero mock: the "to review" queue, with OT-4830 selected and its failure-mode picker open on "Usure roulement".
Detail visual: one work order before and after review (CMMS text on one side, failure record on the other).
"""
FR = dict(
 meta_title="Revue des ordres de travail · Summit RMS",
 meta_desc="Une file « à\u00a0analyser » rassemble les ordres de travail clôturés de votre GMAO. Rattachez chaque panne à un mode de défaillance de l'AMDEC en quelques clics. Démo sur demande.",
 h1_a="Chaque panne ", h1_em="rattachée", h1_b=" au bon mode de défaillance.",
 lead="Les ordres de travail clôturés dans votre GMAO arrivent dans une file « à\u00a0analyser ». Vous rattachez chaque panne à un mode de défaillance de l'AMDEC en quelques clics. L'historique se range sous le bon mode, sans passer par un tableur.",
 pains_h2="Vos ordres de travail disent ce qui a été fait. Rarement pourquoi.",
 pains=[
  ("Pas de mode à la clôture", "La plupart des GMAO ne demandent pas le mode de défaillance quand un ordre de travail est clôturé. Le temps et la pièce sont saisis, la cause rarement."),
  ("Des soirées dans Excel", "Pour savoir ce qui casse vraiment, l'ingénieur fiabilité reprend l'historique dans un tableur et le relit ligne par ligne."),
  ("Une AMDEC sans retour du terrain", "Sans mode de défaillance sur les pannes, vous ne pouvez pas comparer les occurrences cotées en atelier avec ce qui arrive réellement."),
 ],
 steps_h2="De l'ordre de travail clôturé à la panne qualifiée",
 steps=[
  ("Les ordres de travail arrivent", "Summit RMS lit les ordres de travail clôturés de votre GMAO, par import de fichier ou par un connecteur dédié. Il ne remplace rien dans la GMAO."),
  ("La file se remplit", "Chaque panne sans mode de défaillance attend dans la file « à\u00a0analyser ». Les ordres de travail préventifs n'y entrent pas. Un compteur montre combien il en reste."),
  ("Vous rattachez le mode", "Chaque panne s'affiche avec sa description, et un lien ouvre son détail et ses ordres de travail. Vous choisissez le mode de défaillance dans l'AMDEC et complétez la panne si besoin."),
  ("L'historique travaille", "La panne rattachée quitte la file et alimente l'AMDEC dynamique, les indicateurs de fiabilité et la vue de priorisation."),
 ],
 detail_h2="Ce que la revue ajoute à un ordre de travail",
 detail_p="D'un côté, l'ordre de travail tel qu'il sort de la GMAO : un texte, du temps passé, une pièce. De l'autre, la panne telle que Summit RMS l'enregistre, avec son mode de défaillance.",
 detail_points=[
  ("Repris de l'ordre de travail :", "l'équipement, la date de détection et la durée d'arrêt. Si la GMAO ne les fournit pas, vous les saisissez."),
  ("Ajouté à la revue :", "le mode de défaillance, choisi dans l'AMDEC. La fiche de la panne dit aussi si la dégradation a été vue avant : oui, non ou inconnu."),
  ("Facultatif jusqu'à la revue :", "sans mode, la panne reste dans la file et ne compte dans le MTBF d'aucun mode."),
 ],
 feats_h2="Ce que vous faites dans la revue des ordres de travail",
 feats=[
  ("File", "Une file « à\u00a0analyser »", "Les pannes issues de vos ordres de travail y sont groupées par équipement, les plus urgents en tête. Ce qui n'est pas une panne peut en être écarté."),
  ("Rattachement", "Un mode en quelques clics", "Vous reliez chaque panne à un mode de défaillance de votre AMDEC. S'il manque, vous le créez depuis la file, avec l'AMDEC de l'équipement si elle n'existe pas encore."),
  ("Saisie", "Import ou saisie manuelle", "L'import depuis la GMAO pré-remplit les champs. Chacun a sa saisie manuelle, pour ce que la GMAO ne contient pas."),
  ("Arbre", "Du composant à l'équipement", "Une panne saisie sur un composant compte aussi pour l'équipement parent, à chaque niveau de l'arbre."),
  ("Préventif", "OT préventifs et gammes", "Un ordre de travail préventif peut être rattaché à une gamme du plan de maintenance, par import ou à la main."),
  ("Suivi", "Pannes en attente signalées", "La page d'un plan de maintenance affiche par exemple « 3 pannes sans mode de défaillance sur la période », avec un lien vers ces pannes dans l'historique."),
 ],
 data_h2="Ce que la revue lit, et ce qu'elle ajoute",
 data_p="La revue part des ordres de travail de votre GMAO. Ce que la GMAO ne contient pas se saisit directement dans l'outil.",
 data=[
  ("Ordres de travail clôturés", "Numéro, équipement et description de l'intervention", 'imp'),
  ("Date de détection et durée d'arrêt", "Pour chaque panne", 'imp'),
  ("Structure d'équipements", "Équipements et composants, pour qu'une panne compte aussi au niveau parent", 'imp'),
  ("Modes de défaillance de l'AMDEC", "La liste dans laquelle vous choisissez", 'imp'),
  ("Mode de défaillance de la panne", "Choisi à la revue. La dégradation vue avant la panne se note sur sa fiche", 'inp'),
  ("Gamme du plan de maintenance", "Pour rattacher les ordres de travail préventifs", 'imp'),
 ],
 flow_in=('cmms', "Les ordres de travail clôturés de votre GMAO, lus sans rien y modifier."),
 flow_self="Chaque panne qualifiée : équipement, date de détection, durée d'arrêt et mode de défaillance.",
 flow_out=('amdec', "Les pannes, chacune rattachée à un mode de défaillance."),
 faq=[
  ("Faut-il changer la clôture des OT dans notre GMAO ?", "Non. Summit RMS lit les ordres de travail clôturés tels qu'ils sont et ne remplace rien dans votre GMAO. Le mode de défaillance s'ajoute dans Summit RMS, à la revue."),
  ("Et si notre GMAO n'a pas de connecteur ?", "L'import par fichier fonctionne depuis n'importe quelle GMAO. Et chaque champ a sa saisie manuelle : une panne peut aussi être saisie directement dans Summit RMS."),
  ("Que deviennent les pannes pas encore analysées ?", "Elles restent dans la file « à\u00a0analyser ». Tant qu'elles n'ont pas de mode, elles ne comptent dans le MTBF d'aucun mode, et les plans de maintenance concernés le signalent."),
  ("Qui rattache l'historique existant ?", "Nous le faisons avec vos équipes, en ateliers, pendant le pilote. Ensuite, vous traitez la file au fil des clôtures."),
 ],
 read=[("Lire l'article : combien de codes de défaillance dans la GMAO, et lesquels", 'codes-de-defaillance-gmao')],
 cta_h2="Voyez une panne passer de l'OT à l'AMDEC",
 cta_p="En 30 minutes, nous vous montrons la revue des ordres de travail sur un parc fictif de 112 équipements, puis nous regardons ce que donnerait un pilote sur vos données.",
 mock=dict(
  title="Revue des OT", tag="Données d'exemple",
  q="À analyser", qn="14", qn_unit="ordres de travail",
  rows=[("OT-4830", "Pompe P-104", "Roulement remplacé"),
        ("OT-4827", "Compresseur K-2", "Clapet de refoulement changé"),
        ("OT-4825", "Convoyeur C-12", "Bande recentrée"),
        ("OT-4821", "Presse PR-7", "Flexible hydraulique remplacé")],
  pick="Mode de défaillance · AMDEC Pompe P-104",
  modes=["Usure roulement", "Fuite garniture", "Désalignement", "Cavitation"],
  aria="Exemple de file à analyser : 14 ordres de travail clôturés. L'OT-4830, roulement remplacé sur la pompe P-104, est rattaché au mode de défaillance usure roulement.",
  d_title="Avant et après la revue",
  d_src="GMAO", d_src_id="OT-4830 · Clôturé", d_src_sub="Pompe P-104 · 12/03/2026",
  d_txt="Roulement côté accouplement remplacé. Bruit anormal signalé depuis deux jours.",
  d_facts=["Arrêt 4 h", "Main-d'œuvre 3,5 h", "1 roulement"],
  d_gap=("Mode de défaillance", "non renseigné"),
  d_rec="Summit RMS", d_rec_id="Panne",
  d_fields=[("Équipement", "Pompe P-104", 'cp'), ("Date de détection", "12/03/2026", 'cp'), ("Durée d'arrêt", "4 h", 'cp'),
            ("Mode de défaillance", "Usure roulement", 'mode'), ("Dégradation vue avant la panne", "Oui", 'add')],
  d_arw="Revue",
  d_leg_cp="Repris de l'OT", d_leg_add="Ajouté à la revue",
  d_foot="Compte désormais dans le MTBF de « Usure roulement »",
  d_aria="L'OT-4830 dans la GMAO : roulement remplacé sur la pompe P-104, avec un arrêt de 4 heures, du temps passé et une pièce, mais sans mode de défaillance. Après la revue, la panne reprend l'équipement, la date de détection et la durée d'arrêt, et ajoute le mode usure roulement et une dégradation vue avant la panne.",
 ),
)

EN = dict(
 meta_title="Work order review · Summit RMS",
 meta_desc="A \"to review\" queue gathers the closed work orders from your CMMS. Link each failure to an FMECA failure mode in a few clicks. Demo on request.",
 h1_a="Every failure ", h1_em="linked", h1_b=" to the right failure mode.",
 lead="Work orders closed in your CMMS land in a \"to review\" queue. You link each failure to an FMECA failure mode in a few clicks. Your history files itself under the right mode, with no spreadsheet in between.",
 pains_h2="Your work orders say what was done. Rarely why.",
 pains=[
  ("No mode at closure", "Most CMMS do not ask for the failure mode when a work order is closed. Time and parts are recorded, the cause rarely is."),
  ("Evenings in Excel", "To find out what really fails, the reliability engineer copies the history into a spreadsheet and reads it line by line."),
  ("An FMECA with no field feedback", "Without a failure mode on each failure, you cannot compare the occurrence rated in the workshop with what actually happens."),
 ],
 steps_h2="From a closed work order to a qualified failure",
 steps=[
  ("Work orders come in", "Summit RMS reads the closed work orders from your CMMS, by file import or through a dedicated connector. It replaces nothing in the CMMS."),
  ("The queue fills up", "Every failure without a failure mode waits in the \"to review\" queue. Preventive work orders stay out of it. A count shows how many are left."),
  ("You link the mode", "Each failure shows its description, and a link opens its details and work orders. You pick the failure mode from the FMECA and complete the failure record if needed."),
  ("History goes to work", "The linked failure leaves the queue and feeds the dynamic FMECA, the reliability indicators and the prioritization view."),
 ],
 detail_h2="What the review adds to a work order",
 detail_p="On one side, the work order as it leaves your CMMS: some text, time spent, a part. On the other, the failure as Summit RMS records it, with its failure mode.",
 detail_points=[
  ("Carried over from the work order:", "the asset, the detection date and the downtime. If your CMMS does not provide them, you enter them."),
  ("Added at review:", "the failure mode, picked from the FMECA. The failure record also says whether degradation was seen beforehand: yes, no or unknown."),
  ("Optional until review:", "without a mode, the failure stays in the queue and counts towards no mode's MTBF."),
 ],
 feats_h2="What you do in work order review",
 feats=[
  ("Queue", "A \"to review\" queue", "Failures from your work orders are grouped by asset, the most urgent first. Anything that is not a failure can be set aside."),
  ("Linking", "A mode in a few clicks", "You link each failure to a failure mode in your FMECA. If the mode is missing, you create it from the queue, along with the asset's FMECA if it has none yet."),
  ("Entry", "Import or manual entry", "Import from your CMMS pre-fills the fields. Each one has its own manual entry, for whatever your CMMS does not hold."),
  ("Tree", "From component to asset", "A failure logged on a component also counts for its parent asset, at every level of the tree."),
  ("Preventive", "Preventive work orders", "A preventive work order can be linked to a routine in the maintenance plan, by import or by hand."),
  ("Follow-up", "Pending failures flagged", "A maintenance plan page shows when failures on its assets still have no failure mode in the period, with a link to those failures in the history."),
 ],
 data_h2="What the review reads, and what it adds",
 data_p="The review starts from your CMMS work orders. Whatever your CMMS lacks is entered directly in the software.",
 data=[
  ("Closed work orders", "Number, asset and description of the job", 'imp'),
  ("Detection date and downtime", "For each failure", 'imp'),
  ("Asset structure", "Assets and components, so a failure also counts at the parent level", 'imp'),
  ("FMECA failure modes", "The list you pick from", 'imp'),
  ("Failure mode of the failure", "Picked at review. Degradation seen beforehand is noted on the failure record", 'inp'),
  ("Maintenance plan routine", "To link preventive work orders", 'imp'),
 ],
 flow_in=('cmms', "The closed work orders from your CMMS, read without changing anything there."),
 flow_self="Each failure qualified: asset, detection date, downtime and failure mode.",
 flow_out=('amdec', "The failures, each linked to a failure mode."),
 faq=[
  ("Do we have to change how work orders are closed in our CMMS?", "No. Summit RMS reads closed work orders as they are and replaces nothing in your CMMS. The failure mode is added in Summit RMS, during review."),
  ("What if there is no connector for our CMMS?", "File import works from any CMMS. And every field has its own manual entry: a failure can also be entered directly in Summit RMS."),
  ("What happens to failures nobody has reviewed yet?", "They stay in the \"to review\" queue. Until they have a mode, they count towards no mode's MTBF, and the maintenance plans concerned flag them."),
  ("Who links our existing history?", "We do it with your teams, in workshops, during the pilot. After that, you work through the queue as work orders are closed."),
 ],
 read=[("Read the article: how many failure codes in the CMMS, and which ones", 'cmms-failure-codes')],
 cta_h2="See a failure go from work order to FMECA",
 cta_p="In 30 minutes, we show you work order review on a fictional fleet of 112 assets, then look at what a pilot on your data would involve.",
 mock=dict(
  title="Work order review", tag="Sample data",
  q="To review", qn="14", qn_unit="work orders",
  rows=[("WO-4830", "Pump P-104", "Bearing replaced"),
        ("WO-4827", "Compressor K-2", "Discharge valve changed"),
        ("WO-4825", "Conveyor C-12", "Belt realigned"),
        ("WO-4821", "Press PR-7", "Hydraulic hose replaced")],
  pick="Failure mode · FMECA Pump P-104",
  modes=["Bearing wear", "Seal leak", "Misalignment", "Cavitation"],
  aria="Sample review queue: 14 closed work orders. WO-4830, bearing replaced on pump P-104, is linked to the failure mode bearing wear.",
  d_title="Before and after review",
  d_src="CMMS", d_src_id="WO-4830 · Closed", d_src_sub="Pump P-104 · 12 Mar 2026",
  d_txt="Coupling-side bearing replaced. Abnormal noise reported for two days.",
  d_facts=["Downtime 4 h", "Labour 3.5 h", "1 bearing"],
  d_gap=("Failure mode", "not recorded"),
  d_rec="Summit RMS", d_rec_id="Failure",
  d_fields=[("Asset", "Pump P-104", 'cp'), ("Detection date", "12 Mar 2026", 'cp'), ("Downtime", "4 h", 'cp'),
            ("Failure mode", "Bearing wear", 'mode'), ("Degradation seen before the failure", "Yes", 'add')],
  d_arw="Review",
  d_leg_cp="Carried over from the WO", d_leg_add="Added at review",
  d_foot="Now counts in the Bearing wear MTBF",
  d_aria="WO-4830 in the CMMS: bearing replaced on pump P-104, with 4 hours of downtime, labour and a part, but no failure mode. After review, the failure carries over the asset, detection date and downtime, and adds the failure mode bearing wear and degradation seen before the failure.",
 ),
)

CSS = r"""
/* module 01: review queue with a failure-mode picker (hero), one work order before and after review (detail) */
.m-revue .wo-count{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:0 2px 12px;border-bottom:1px solid var(--line)}
.m-revue .wo-q{display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:var(--fg2)}
.m-revue .wo-q::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--gold)}
.m-revue .wo-n{font-size:13px;color:var(--muted);white-space:nowrap}
.m-revue .wo-n b{font-family:var(--mono);font-weight:500;font-size:20px;line-height:1;color:var(--fg);margin-right:6px;font-variant-numeric:tabular-nums}
.m-revue .wo-list{display:flex;flex-direction:column;margin-top:10px}
.m-revue .wo-row{padding:10px 12px;border-radius:10px;font-size:14px}
.m-revue .wo-row + .wo-row{margin-top:2px}
.m-revue .wo-row:not(.on) + .wo-row:not(.on){border-top:1px solid var(--line);border-radius:0 0 10px 10px}
.m-revue .wo-row.on{background:var(--raised);box-shadow:inset 3px 0 0 var(--gold);padding-bottom:14px}
.m-revue .wo-line{display:flex;align-items:baseline;gap:10px;min-width:0}
.m-revue .wo-id{flex:none;font-family:var(--mono);font-size:12.5px;color:var(--muted)}
.m-revue .wo-t{flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--muted)}
.m-revue .wo-t b{font-weight:600;color:var(--fg)}
.m-revue .wo-row.on .wo-t{color:var(--fg)}
.m-revue .wo-pick{margin-top:12px;padding-top:12px;border-top:1px dashed var(--line)}
.m-revue .wo-pick-h{display:block;font-size:12.5px;color:var(--muted);margin-bottom:9px}
.m-revue .wo-opts{display:flex;flex-wrap:wrap;gap:7px}
.m-revue .wo-opts .chip{padding:4px 11px 4px 9px}
.m-revue .wo-opts .chip svg{width:12px;height:12px;flex:none}
.m-revue .wo-opt{display:inline-flex;align-items:center;gap:7px;border:1px solid var(--line);background:var(--surface);color:var(--fg2);border-radius:999px;padding:3px 11px 3px 9px;font-size:13px;line-height:1.5}
.m-revue .wo-opt::before{content:"";flex:none;width:9px;height:9px;border-radius:50%;border:1.5px solid var(--mist)}

.m-revue .wo-wrap{container-type:inline-size}
.m-revue .wo-pair{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1.08fr);align-items:start}
.m-revue .wo-card{min-width:0;border-radius:10px;padding:14px;display:flex;flex-direction:column;gap:10px;font-size:14px;line-height:1.45}
.m-revue .wo-src{border:1px dashed var(--line);background:var(--bg)}
.m-revue .wo-rec{border:1.5px solid var(--fg2);background:var(--surface)}
.m-revue .wo-ch{display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap}
.m-revue .wo-where{font-family:var(--mono);font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.m-revue .wo-rec .wo-where{color:var(--fg2)}
.m-revue .wo-ch b{font-size:14px;font-weight:600}
.m-revue .wo-sub{font-family:var(--mono);font-size:12px;color:var(--muted);margin-top:-6px}
.m-revue .wo-txt{margin:0;color:var(--fg);font-size:14px}
.m-revue .wo-facts{display:flex;flex-wrap:wrap;gap:6px}
.m-revue .wo-facts span{font-family:var(--mono);font-size:12px;color:var(--fg2);background:var(--raised);border-radius:5px;padding:1px 7px}
.m-revue .wo-gap{margin:0;border:1.5px dashed var(--line);border-radius:7px;padding:6px 9px}
.m-revue .wo-gap dt,.m-revue .wo-f dt{font-size:12.5px;color:var(--muted);line-height:1.3}
.m-revue .wo-gap dd{margin:2px 0 0;font-style:italic;color:var(--muted)}
.m-revue .wo-rec dl{margin:0;display:grid;grid-template-columns:minmax(0,1fr);gap:4px}
.m-revue .wo-f{position:relative;padding:5px 8px 5px 15px;border-radius:7px}
.m-revue .wo-f::before{content:"";position:absolute;left:5px;top:8px;bottom:8px;width:3px;border-radius:2px;background:var(--mist)}
.m-revue .wo-f.add{background:var(--raised)}
.m-revue .wo-f.add::before{background:var(--gold)}
.m-revue .wo-f dd{margin:1px 0 0;font-weight:600;font-size:14.5px}
.m-revue .wo-mode{display:inline-flex;align-items:center;gap:6px;background:var(--gold);color:var(--on-gold);border-radius:999px;padding:1px 10px 1px 8px;font-size:13px;font-weight:600}
.m-revue .wo-mode svg{width:11px;height:11px;flex:none}
.m-revue .wo-arw{align-self:center;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:0 7px;color:var(--fg2)}
.m-revue .wo-arw svg{width:22px;height:22px}
.m-revue .wo-arw span{font-family:var(--mono);font-size:10.5px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.m-revue .wo-leg{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:14px;font-size:13px;color:var(--muted)}
.m-revue .wo-leg span{display:inline-flex;align-items:center;gap:7px}
.m-revue .wo-leg i{display:inline-block;width:4px;height:14px;border-radius:2px;background:var(--mist)}
.m-revue .wo-leg i.add{background:var(--gold)}
.m-revue .wo-foot{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-family:var(--mono);font-size:12.5px;color:var(--fg2)}
@container (max-width:470px){
  .m-revue .wo-pair{grid-template-columns:minmax(0,1fr)}
  .m-revue .wo-arw{flex-direction:row;padding:8px 0;gap:8px}
  .m-revue .wo-arw svg{transform:rotate(90deg)}
  .m-revue .wo-rec dl{grid-template-columns:repeat(2,minmax(0,1fr))}
  .m-revue .wo-f.add{grid-column:1 / -1}
  .m-revue .wo-f:nth-child(3){grid-column:1 / -1}
}
@media (prefers-reduced-motion: no-preference){
  .m-revue .wo-row{animation:rise .55s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0ms)}
  .m-revue .wo-pick{animation:fade .5s 1.35s ease-out both}
  .io-focus .m-revue .mp-detail.in .wo-arw{animation:fade .4s .2s ease-out both}
  .io-focus .m-revue .mp-detail.in .wo-f.add{animation:wo-hl .7s .45s ease-out both}
  .io-focus .m-revue .mp-detail.in .wo-mode{animation:snap .45s .75s cubic-bezier(.3,1.6,.5,1) both}
  .io-focus .m-revue .mp-detail.in .wo-foot{animation:rise .5s 1.1s cubic-bezier(.2,.7,.2,1) both}
}
@keyframes wo-hl{from{background:transparent}}
@media (max-width:640px){.m-revue .wo-row{padding:9px 10px}.m-revue .wo-row.on{padding-bottom:12px}.m-revue .wo-n b{font-size:18px}}
"""

CHECK_I = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m3.2 8.6 3 3 6.6-7.2" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_I = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12h15m-5-5 5 5-5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def hero_mock(L, t):
    m = L['mock']
    rows = []
    for n, (wid, asset, txt) in enumerate(m['rows']):
        line = f'<div class="wo-line"><span class="wo-id">{t(wid)}</span><span class="wo-t"><b>{t(asset)}</b> · {t(txt)}</span></div>'
        d = 700 + n * 120
        if n == 0:
            opts = ''.join(f'<span class="chip">{CHECK_I}{t(x)}</span>' if k == 0 else f'<span class="wo-opt">{t(x)}</span>'
                           for k, x in enumerate(m['modes']))
            rows.append(f'<div class="wo-row on" style="--d:{d}ms">{line}<div class="wo-pick"><span class="wo-pick-h">{t(m["pick"])}</span>'
                        f'<div class="wo-opts">{opts}</div></div></div>')
        else:
            rows.append(f'<div class="wo-row" style="--d:{d}ms">{line}</div>')
    return f'''<div class="mock" role="img" aria-label="{t(m["aria"])}"><div class="mock-h"><b>{t(m["title"])}</b><span>{t(m["tag"])}</span></div>
<div class="wo-count"><span class="wo-q">{t(m["q"])}</span><span class="wo-n"><b>{t(m["qn"])}</b>{t(m["qn_unit"])}</span></div>
<div class="wo-list">{''.join(rows)}</div></div>'''


def detail_visual(L, t):
    m = L['mock']
    facts = ''.join(f'<span>{t(f)}</span>' for f in m['d_facts'])
    fields = []
    for label, val, kind in m['d_fields']:
        v = f'<span class="wo-mode">{CHECK_I}{t(val)}</span>' if kind == 'mode' else t(val)
        fields.append(f'<div class="wo-f{"" if kind == "cp" else " add"}"><dt>{t(label)}</dt><dd>{v}</dd></div>')
    src = (f'<div class="wo-card wo-src"><div class="wo-ch"><span class="wo-where">{t(m["d_src"])}</span><b>{t(m["d_src_id"])}</b></div>'
           f'<div class="wo-sub">{t(m["d_src_sub"])}</div><p class="wo-txt">{t(m["d_txt"])}</p><div class="wo-facts">{facts}</div>'
           f'<dl class="wo-gap"><dt>{t(m["d_gap"][0])}</dt><dd>{t(m["d_gap"][1])}</dd></dl></div>')
    rec = (f'<div class="wo-card wo-rec"><div class="wo-ch"><span class="wo-where">{t(m["d_rec"])}</span><b>{t(m["d_rec_id"])}</b></div>'
           f'<dl>{"".join(fields)}</dl></div>')
    arw = f'<div class="wo-arw">{ARROW_I}<span>{t(m["d_arw"])}</span></div>'
    return f'''<div class="mp-vis-h"><b>{t(m["d_title"])}</b><span>{t(m["tag"])}</span></div>
<div class="wo-wrap"><div class="wo-pair" role="img" aria-label="{t(m["d_aria"])}">{src}{arw}{rec}</div></div>
<div class="wo-leg" aria-hidden="true"><span><i></i>{t(m["d_leg_cp"])}</span><span><i class="add"></i>{t(m["d_leg_add"])}</span></div>
<div class="wo-foot">{t(m["d_foot"])}</div>'''
