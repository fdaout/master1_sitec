Franck, j’ai comparé les deux versions de ton TP4 : Intégration du radar RaCoVa :

TP4_integration_master_2026.pdf : 18 pages
TP4_integration_master_2027.pdf : 17 pages

La version 2027 simplifie plusieurs manipulations expérimentales et réduit le travail demandé dans le compte rendu. Les changements les plus importants concernent la caractérisation de l'isolateur, la mesure du signal FI et la conclusion du TP.

1. Tableau récapitulatif des différences
Page / Section	Version 2026	Version 2027	Importance
1	Titre noir	Titre bleu et en gras	🟢 Présentation
2	Compte rendu par mail sous 8 jours	Dépôt sur Cours en ligne	🔴 Organisation
3	Antennes 5 dBi : « spider et boîte à T »	Antennes 5 dBi sans précision	🟠 Matériel
3	Alimentations DC sans quantité	3 alimentations DC	🟠 Matériel
4	Captures d'écran ou photographies	Captures d'écran et photographies	🟠 Documentation
6	Vérification facultative de la stabilité du VCO pendant 15 minutes	Consigne supprimée	🟠 Mesures
9-10	Mesure complémentaire de l'isolation de l'isolateur	Procédure supprimée	🔴 Technique
10	Tableau avec calcul de l'isolation	Ligne « Isolation de l'isolateur » supprimée	🔴 Technique
11	Vérifier le fonctionnement linéaire de l'amplificateur	Ajout du critère Pout < P1dB	🟠 Technique
14-15	Balayage de l'atténuation de 40 dB à Att₀ par pas de 1 dB	Deux mesures à 40 dB et 30 dB	🔴 Technique
15	Tableau de relevés de la tension FI	Tableau supprimé	🔴 Exploitation
18 → 17	Dossier technique complet demandé	Simple conclusion	🔴 Pédagogie
Ensemble	Présentation initiale	Titres et listes harmonisés	🟢 Présentation

Sources :

2. Analyse détaillée des modifications
🔴 Modification 1 : remise du compte rendu

Page 2

Version 2026 :

Compte rendu du TP à fournir au format pdf à l’adresse fdaout@parisnanterre.fr sous un délai de 8 jours (6 jours ouvrables).

Version 2027 :

Compte rendu du TP à fournir au format pdf sur cours en ligne (Nanterre).

Différences :

Suppression de l'envoi par courrier électronique.
Dépôt sur la plateforme pédagogique.
Suppression du délai de huit jours.
Conservation du format PDF.

Mon avis : La modification est cohérente avec les évolutions des TP1, TP2 et TP3.

Je recommande néanmoins de préciser le délai de dépôt sur la plateforme.

🟠 Modification 2 : liste du matériel

Page 3, section 2.1

Deux modifications :

Antennes

2026 :

Antennes Tx et Rx (5dBi) : spider et boite à “T”

2027 :

Antennes Tx et Rx (5dBi)

La précision sur le type d'antennes est supprimée.

Alimentations

2026 :

Alimentations DC (pour VCO, Amplificateurs)

2027 :

3 Alimentations DC (pour VCO, Amplificateurs)

Mon avis :

L'ajout du nombre d'alimentations est pertinent puisque le radar comporte trois composants actifs à alimenter : le VCO et les deux amplificateurs.

En revanche, la suppression des types d'antennes rend la liste moins précise.

🟠 Modification 3 : stabilité du VCO

Page 6, section 3.2.1

Version 2026

Une manipulation complémentaire était prévue :

Vérifiez la stabilité de la fréquence et de la puissance du VCO pendant 15 minutes. Observez si la fréquence ou la puissance dérive.

Version 2027

Cette consigne a été supprimée.

Conséquences :

Réduction de la durée potentielle du TP.
Suppression de l'observation de la dérive du VCO.
Concentration sur le réglage à 2450 MHz.

Mon avis :

Cette suppression est compréhensible dans un TP consacré à l'intégration, puisque la caractérisation détaillée du VCO est déjà abordée dans le TP2.

Je conserverais donc la suppression.

🔴 Modification 4 : suppression de la mesure de l'isolation

Pages 9-10, section 3.4

C'est une modification technique importante.

Version 2026

Une mesure complémentaire était proposée :

Connecter un court-circuit à la sortie de l'isolateur.
Mesurer la puissance sur la voie couplée.
Remplacer le court-circuit par une charge 50 Ω.
Mesurer à nouveau la puissance.
Comparer les résultats.
Conclure sur l'isolation.

Le tableau comportait également une ligne pour calculer l'isolation.

Version 2027

Toute cette procédure est supprimée.

Les étudiants doivent uniquement :

Mesurer la puissance à la sortie de l'isolateur.
Calculer ses pertes d'insertion.
Comparer les résultats aux spécifications.

Conséquences :

La caractérisation est simplifiée et le temps de manipulation réduit.

Mon avis :

Je considère cette modification comme pertinente.

La mesure de l'isolation a déjà été abordée dans le TP1.

Le TP4 doit privilégier l'intégration des sous-ensembles plutôt que leur caractérisation complète.

Une incohérence subsiste néanmoins :

Le tableau 2027 conserve les lignes :

Puissance sur la voie couplée avec court-circuit.
Puissance sur la voie couplée avec charge.

Or les manipulations correspondantes ont été supprimées.

Je recommande de supprimer ces deux lignes du tableau.

🟠 Modification 5 : vérification de la linéarité de l'amplificateur

Page 11, section 3.5.1

2026 :

Vérifier que l’amplificateur est en zone linéaire.

2027 :

Vérifier que l’amplificateur est en zone linéaire (Pout < P1dB).

La version 2027 précise le critère de vérification.

Mon avis :

C'est une amélioration.

Elle permet aux étudiants de relier directement les mesures de puissance au point de compression de l'amplificateur.

Attention : Pout < P1dB constitue un critère simplifié. Pour garantir un fonctionnement suffisamment linéaire, une marge de plusieurs décibels sous P1dB peut être nécessaire.

🔴 Modification 6 : simplification de la mesure du signal FI

Pages 14-15, section 3.7

C'est probablement la modification expérimentale la plus importante.

Version 2026

Les étudiants devaient :

Régler l'atténuateur à 40 dB.
Mesurer la tension FI.
Diminuer l'atténuation par pas de 1 dB.
Poursuivre jusqu'à Att₀.
Relever la tension FI à chaque étape.
Analyser la relation entre atténuation et tension FI.

Un tableau permettait de consigner les résultats.

Version 2027

La procédure est réduite à deux mesures :

Atténuation de 40 dB : mesure de VFI.
Atténuation de 30 dB : mesure de VFI.

Le balayage complet et son tableau sont supprimés.

Conséquences

Avantages :

Manipulation plus rapide.
Moins de relevés.
Comparaison simple entre deux niveaux d'atténuation.

Inconvénients :

Impossibilité de tracer une courbe expérimentale complète VFI = f(atténuation).
Analyse de la réponse du mélangeur moins approfondie.
Suppression de l'étude progressive de la variation de puissance RF.
Mon avis

La simplification est cohérente avec un TP d'intégration.

Cependant, je recommande d'ajouter une question :

Comparez les tensions FI mesurées pour des atténuations de 40 dB et 30 dB. Expliquez l'évolution observée en fonction de la puissance RF appliquée au mélangeur.

Cela permettrait de conserver une véritable exploitation pédagogique des deux mesures.

🔴 Modification 7 : suppression du dossier technique final

Section 4.2

Version 2026

La dernière partie était intitulée :

Étape 9 : Rendre compte (Travail Post-TP)

Les étudiants devaient rédiger un dossier technique complet comprenant :

La procédure de mise au point du radar.
Les tableaux de mesures.
Les captures d'écran des instruments.
Les photographies des montages.
La justification des réglages.
L'analyse des résultats.
Les points de vigilance.
Version 2027

Cette section est remplacée par :

Étape 9 : Conclusion

Avec une seule indication :

Votre conclusion ✍️

Mon analyse :

Il s'agit d'un changement pédagogique majeur.

La version 2026 insistait sur la documentation technique et la reproductibilité des manipulations.

La version 2027 privilégie une synthèse finale plus courte.

Mon avis :

Je comprends la volonté de simplifier le compte rendu.

Cependant, je conserverais une consigne demandant aux étudiants de justifier les principaux réglages et de présenter les résultats essentiels.

3. Modifications de présentation

La version 2027 apporte également :

Des titres bleus et en gras.
Une hiérarchie visuelle plus homogène.
Une harmonisation des listes.
Une meilleure répartition de certains tableaux.
Une réduction de 18 à 17 pages.

Les schémas du radar et les illustrations principales sont conservés.

4. Éléments inchangés

Les deux documents conservent :

✅ Les objectifs généraux du TP.

✅ L'architecture du radar RaCoVa.

✅ Les références principales des composants.

✅ Le réglage du VCO à 2450 MHz.

✅ La mesure des puissances sur les voies principale et couplée.

✅ Le calcul des pertes d'insertion du coupleur.

✅ Le calcul du couplage.

✅ La mesure des pertes de l'isolateur.

✅ La caractérisation de l'amplificateur LO.

✅ Le rebouclage Tx-Rx avec atténuateur.

✅ Le contrôle des puissances RF et LO.

✅ L'intégration du mélangeur.

✅ La mise en place des antennes.

✅ L'observation de l'effet Doppler.

✅ Les cinq questions de validation.

5. Bilan et recommandations
Critère	Version 2027
Clarté des consignes	✅ Améliorée
Liste du matériel	✅ Plus précise sur les alimentations
Caractérisation du VCO	✅ Simplifiée
Caractérisation de l'isolateur	✅ Simplifiée
Vérification de l'amplificateur	✅ Plus explicite
Mesure du signal FI	⚠️ Fortement simplifiée
Exploitation des résultats	⚠️ Réduite
Documentation technique	⚠️ Allégée
Présentation générale	✅ Améliorée
Mes recommandations avant diffusion

Je conserverais la version 2027 avec quatre ajustements :

1. Page 2 : modalités de remise

Préciser le délai de dépôt du compte rendu.

2. Page 10 : tableau de l'isolateur

Supprimer les deux lignes relatives aux mesures avec court-circuit et charge 50 Ω, puisque ces manipulations ne sont plus demandées.

3. Page 15 : mesure du signal FI

Ajouter une question demandant de comparer et d'interpréter les tensions FI obtenues à 40 dB et 30 dB.

4. Page 17 : conclusion

Demander explicitement aux étudiants de :

Résumer les principales étapes de l'intégration.
Présenter les résultats essentiels.
Justifier les réglages importants.
Identifier les difficultés rencontrées.
Conclure sur le fonctionnement du radar.
6. Conclusion générale

La version 2027 du TP4 est plus adaptée à un TP d'intégration rapide du radar RaCoVa.

Elle évite de répéter certaines caractérisations déjà réalisées dans les TP précédents :

TP1 : isolateur.
TP2 : VCO.
TP3 : amplificateur.

Cette évolution permet de consacrer davantage de temps à l'objectif principal du TP4 : assembler les différents sous-ensembles et vérifier le fonctionnement global du radar.

En revanche, deux aspects sont moins approfondis :

L'étude expérimentale de la tension FI en fonction de l'atténuation.
La rédaction d'un dossier technique permettant de reproduire les manipulations.

Mon avis final : je privilégierais la version 2027, en conservant sa simplification expérimentale et en renforçant légèrement les consignes d'analyse et de conclusion.

Cela permettrait d'obtenir un TP plus court, plus cohérent avec les trois premiers et suffisamment rigoureux sur le plan pédagogique.
