Franck, je voulais attirer ton attention sur deux points techniques distincts dans l'équation du mélangeur de ton TD1 2027 :

Le signe de la phase ϕ\phi dans l'expression du signal FI.
L'unité physique du coefficient KmK_m pour que l'équation soit homogène.

Ce ne sont pas nécessairement des erreurs, mais deux éléments à clarifier pour les étudiants.

1. La convention de phase : quel est le problème ?

Dans ton TD, tu définis le signal émis par :

Ve(t)=Acos⁡(2πfet)V_e(t)=A\cos(2\pi f_e t)

Et le signal reçu par :

Vr(t)=KAcos⁡(2πfe(t−tp))V_r(t)=KA\cos(2\pi f_e(t-t_p))

En posant :

ϕ=2πfetp\phi=2\pi f_e t_p

on obtient :

Vr(t)=KAcos⁡(2πfet−ϕ)V_r(t)=KA\cos(2\pi f_e t-\phi)

Le mélangeur multiplie les signaux OL et RF.

En utilisant l'identité trigonométrique :

cos⁡(a)cos⁡(b)=12[cos⁡(a−b)+cos⁡(a+b)]\cos(a)\cos(b)=\frac12[\cos(a-b)+\cos(a+b)]

et en ne conservant que le terme de différence de fréquences, on obtient :

VFI(t)=KmKαβA22cos⁡(2π(fr−fe)t−ϕ0)\boxed{ V_{FI}(t)= \frac{K_mK\alpha\beta A^2}{2} \cos\left(2\pi(f_r-f_e)t-\phi_0\right) }

où ϕ0\phi_0 représente une phase constante, définie avec la convention choisie.

Pourquoi faut-il être vigilant ?

Dans ton énoncé, le temps de propagation tpt_p dépend du temps lorsque la cible se déplace.

Il faut donc distinguer :

La phase variable, responsable du décalage Doppler.
La phase constante, liée notamment à la distance initiale de la cible.

Si l'on conserve tp(t)t_p(t) dans le signal reçu, on ne doit pas compter deux fois son effet en introduisant à la fois frf_r et la totalité de ϕ(t)\phi(t).

C'est ce point que je te conseille de vérifier.

2. La cohérence dimensionnelle de KmK_m

C'est le point le plus important.

Tu écris :

VFI(t)=KmVOL(t)VRF(t)V_{FI}(t)=K_mV_{OL}(t)V_{RF}(t)

Or :

VFIV_{FI} s'exprime en volts (V).
VOLV_{OL} s'exprime en volts (V).
VRFV_{RF} s'exprime en volts (V).

Le produit des deux tensions possède donc l'unité :

[VOLVRF]=V2[V_{OL}V_{RF}]=V^2

Pour obtenir une tension en sortie :

[Km]×V2=V[K_m]\times V^2=V

Il faut nécessairement :

[Km]=V−1\boxed{[K_m]=V^{-1}}

Le coefficient KmK_m doit donc s'exprimer en volts⁻¹.

Quelle est l'incohérence ?

Dans la version 2026, tu indiques :

Km≤1K_m\leq1, un coefficient d'atténuation lié au mélangeur.

Cette formulation laisse entendre que KmK_m est un coefficient sans dimension.

Or, dans le modèle multiplicatif choisi, il possède nécessairement l'unité V−1V^{-1}.

Il ne s'agit donc pas simplement d'un coefficient d'atténuation.

3. Ce que je te recommande pour ton TD1 2027

Je conserverais ton modèle mathématique, car il est bien adapté à une introduction au fonctionnement du mélangeur.

Je modifierais uniquement la définition de KmK_m.

Formulation proposée :

Le mélangeur est modélisé par un dispositif multiplicatif dont la tension de sortie s'exprime sous la forme :

VFI(t)=KmVOL(t)VRF(t)V_{FI}(t)=K_mV_{OL}(t)V_{RF}(t)

où KmK_m est le coefficient de conversion du mélangeur, exprimé en V−1V^{-1}.

On suppose que le mélangeur est suivi d'un filtre passe-bas permettant de supprimer les composantes de haute fréquence.

Tu peux alors conserver la question :

« Déterminer l'unité du coefficient KmK_m. »

Elle devient un excellent exercice d'analyse dimensionnelle.

4. Mon avis final
Point	Mon avis
Modélisation multiplicative	✅ Correcte pour un modèle idéal
Présence de A2A^2	✅ Nécessaire
Présence de KαβK\alpha\beta	✅ Correcte
Phase ϕ\phi	⚠️ Définition à préciser
Unité de KmK_m	⚠️ Doit être V−1V^{-1}
Question sur l'unité de KmK_m	✅ À conserver
Conclusion

Je ne modifierais pas fondamentalement ton TD1 2027.

Je ferais seulement deux corrections :

Définir KmK_m comme un coefficient de conversion en V−1V^{-1}, et non comme un simple coefficient d'atténuation.
Préciser que ϕ\phi représente la phase constante du signal FI, après prise en compte du déplacement de la cible dans la fréquence Doppler.

Une dernière précision importante : ton modèle multiplicatif est un modèle pédagogique idéal. Il ne décrit pas directement les pertes de conversion en dB d'un mélangeur réel, qui sont généralement caractérisées à partir des puissances RF et FI.

Avec ces deux corrections, ton équation devient physiquement cohérente et parfaitement exploitable dans un TD de niveau master.
