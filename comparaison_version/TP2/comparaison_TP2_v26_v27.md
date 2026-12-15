Franck, j’ai comparé les deux versions de ton TP consacré à la caractérisation du VCO du radar RaCoVa :

TP2_vco_master_2026.pdf : 10 pages.
TP2_vco_master_2027.pdf : 9 pages.

La version 2027 comporte plusieurs modifications importantes, notamment dans la préparation des mesures, l'étalonnage du banc et l'analyse des résultats.

1. Tableau récapitulatif des différences
Page	Version 2026	Version 2027	Importance
1	Titre en noir	Titre en bleu et en gras	🟢 Présentation
2	Compte rendu PDF par mail sous 8 jours	Dépôt sur cours en ligne (Nanterre)	🔴 Organisation
3	Gabarit fréquence/Vtune	Courbe fréquence/Vtune à 25 °C	🟠 Pédagogie
3	Gabarit puissance/Vtune	Courbe puissance/Vtune à 25 °C	🟠 Pédagogie
3	Valeur de Vtune pour 2450 MHz	Estimation de Vtune à 25 °C	🟠 Précision
5-6	Mesure des pertes des deux chemins RF	Mesure simplifiée centrée sur le powermeter	🔴 Technique
6-7	Calcul de LSA et LPM	Calcul de LPM uniquement	🔴 Technique
7	Tableau comportant les deux pertes	Tableau simplifié	🟠 Technique
7-8	Lecture du marqueur de crête	Fonction PEAK à utiliser à chaque mesure	🟠 Méthode
8	Tracé des courbes mesurées	Superposition avec les courbes de préparation	🔴 Pédagogie
9	Mesure des harmoniques 2 et 3	Précision sur l'analyseur de spectre > 3 GHz	🟠 Technique
Ensemble	Mise en forme initiale	Titres et listes harmonisés	🟢 Présentation
2. Analyse détaillée des principales modifications
🔴 Modification 1 : remise du compte rendu

Page 2

2026 :

Compte rendu du TP à fournir au format pdf à l’adresse fdaout@parisnanterre.fr sous un délai de 8 jours (6 jours ouvrables).

2027 :

Compte rendu du TP à fournir sur cours en ligne (Nanterre).

Différences :

Suppression de l'envoi par mail.
Suppression du délai de huit jours.
Suppression de la mention explicite du format PDF.
Utilisation de la plateforme pédagogique.

Mon avis : Il serait préférable de conserver la précision concernant le format PDF et de définir un délai de remise.

🟠 Modification 2 : préparation des mesures

Page 3, section 2

Trois questions ont été reformulées.

Question 3

2026 :

Le gabarit des fréquences en fonction de Vtune.

2027 :

La courbe des fréquences en fonction de Vtune pour une température de 25°C.

Question 4

2026 :

Le gabarit de la puissance en fonction de Vtune.

2027 :

La courbe de la puissance en fonction de Vtune pour une température de 25°C.

Question 5

2026 :

La valeur de Vtune pour obtenir la fréquence de 2450MHz.

2027 :

Une estimation de la valeur de Vtune pour obtenir la fréquence de 2450 MHz (25°C).

Mon analyse :

Ces modifications sont pertinentes.

Elles permettent :

De préciser les conditions de température.
De mieux distinguer les données théoriques des résultats expérimentaux.
De préparer une comparaison graphique entre les spécifications et les mesures.
🔴 Modification 3 : simplification de l'étalonnage

Pages 5 à 7, section 3.3.2

C'est la modification technique la plus importante.

Version 2026

Deux chemins RF sont caractérisés :

Le chemin vers l'analyseur de spectre, avec la perte LSA.
Le chemin vers le powermeter, avec la perte LPM.

Deux calculs sont demandés :

LSA = PVCOref − PSAmes
LPM = PVCOref − PPMmes
Version 2027

La procédure est simplifiée.

Une seule perte est calculée :

LPM = PVCOref − PPMmes

Le tableau de relevés ne comporte plus les valeurs relatives à LSA.

Conséquences :

Moins de manipulations.
Moins de calculs.
Procédure plus rapide.
Concentration sur la correction de la puissance mesurée.

Mon avis technique :

Cette simplification est cohérente si l'analyseur de spectre sert principalement à mesurer la fréquence du VCO.

En revanche, si les étudiants doivent également exploiter les niveaux de puissance affichés sur l'analyseur, la caractérisation du chemin correspondant reste nécessaire.

Attention : j'ai relevé deux incohérences dans la version 2027.

La procédure parle encore de « calculer la perte du chemin vers l'analyseur de spectre », alors que le calcul concerne désormais le powermeter.
Une instruction demande de relier une sortie du diviseur destinée à l'analyseur de spectre directement au capteur de puissance. Cette formulation est ambiguë.

Ces deux passages méritent d'être corrigés.

🟠 Modification 4 : procédure de mesure de fréquence

Page 7 de la version 2027

Une précision est ajoutée :

Relevez la fréquence du signal (lecture du marqueur de crête, utiliser la fonction PEAK, à chaque mesure).

Intérêt pédagogique :

Cette modification rappelle aux étudiants qu'ils doivent rechercher le maximum du signal à chaque variation de Vtune.

Elle limite le risque de conserver un marqueur sur une ancienne fréquence.

🔴 Modification 5 : comparaison graphique

Section 3.5, analyse des résultats

2026 :

Tracez la fréquence de sortie du VCO (en MHz) en fonction de la tension de commande (Vtune).

2027 :

Tracez la fréquence de sortie du VCO (en MHz) en fonction de la tension de commande (Vtune) sur le même graphique que celui de la préparation.

La même modification est apportée à la courbe de puissance.

Mon avis : c'est une amélioration pédagogique importante.

Les étudiants doivent désormais comparer directement :

Les caractéristiques issues de la documentation du fabricant.
Les résultats expérimentaux.

Cela facilite l'identification des écarts et l'interprétation des mesures.

🟠 Modification 6 : mesure des harmoniques

Page 9, section 5

2026 :

Déterminez la puissance du signal de l’harmonique 2 et 3 pour une fréquence du VCO f0 de 2450MHz.

2027 :

La consigne précédente est conservée avec l'ajout :

Il faut utiliser un analyseur de spectre avec une bande de mesure > 3 GHz.

Attention technique :

Pour une fréquence fondamentale de 2450 MHz :

Harmonique 2 : 4900 MHz
Harmonique 3 : 7350 MHz

Un analyseur limité à 3 GHz ne suffit effectivement pas.

Mais la précision « > 3 GHz » reste insuffisante.

Je recommande d'indiquer une fréquence maximale de mesure d'au moins 7,35 GHz, idéalement supérieure pour disposer d'une marge.

3. Modifications de présentation

La version 2027 présente également plusieurs changements :

Titres en bleu et en gras.
Harmonisation des puces.
Modification de certains espacements.
Réduction du document de 10 à 9 pages.
Réorganisation de certains paragraphes.

La première page illustre notamment cette évolution :

La présentation de 2027 apparaît plus homogène.

4. Éléments inchangés

Les deux documents conservent :

✅ Les objectifs généraux du TP.

✅ La référence du VCO ZX95-2705-S+.

✅ La liste du matériel nécessaire.

✅ Le schéma général du banc de mesure.

✅ La mesure de fréquence en fonction de Vtune.

✅ La mesure de puissance en fonction de Vtune.

✅ La formule de correction de puissance du VCO.

✅ L'étude de la linéarité et de la pente en MHz/V.

✅ L'étude de l'influence de Vcc sur la fréquence.

5. Mon bilan
Critère	Évaluation de la version 2027
Clarté des consignes	✅ Améliorée
Préparation théorique	✅ Plus précise
Procédure d'étalonnage	✅ Simplifiée
Comparaison théorie/mesure	✅ Nettement améliorée
Présentation générale	✅ Améliorée
Cohérence des instructions RF	⚠️ Deux passages à corriger
Consignes sur les harmoniques	⚠️ Bande passante à préciser
Modalités de remise	⚠️ Délai et format à préciser
Conclusion

Je considère la version 2027 comme pédagogiquement meilleure que la version 2026.

Les changements les plus intéressants sont :

La préparation des courbes à 25 °C.
La simplification de l'étalonnage.
La superposition des résultats théoriques et expérimentaux.
L'utilisation systématique de la fonction PEAK.
Mes recommandations avant diffusion aux étudiants

Je corrigerais en priorité quatre points :

Page 6 : remplacer « chemin vers l'analyseur de spectre » par « chemin vers le powermeter ».
Page 6 : clarifier le raccordement de l'analyseur de spectre au diviseur.
Page 9 : remplacer « bande de mesure > 3 GHz » par « fréquence maximale de mesure ≥ 7,35 GHz ».
Page 2 : préciser le format et le délai de remise du compte rendu.

En résumé : la version 2027 est une bonne évolution du TP2, mais quelques corrections techniques sont souhaitables avant sa distribution aux étudiants.
