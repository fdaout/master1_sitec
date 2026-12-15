# TD1 – Principe du radar Doppler à 2,45 GHz

**Durée :** 2 h. **Niveau :** Master 1. **Prérequis :** ondes sinusoïdales, trigonométrie, notion de dBm.

## Objectifs

À la fin du TD, vous saurez :

- démontrer le décalage Doppler d'un radar monostatique ;
- prévoir le signal en sortie d'un mélangeur utilisé en détecteur Doppler ;
- construire les spectres OL, RF et FI avec leurs niveaux ;
- dimensionner l'acquisition (échantillonnage, résolution) pour mesurer une vitesse.

## Formulaire

- $c = 3\times10^{8}\ \text{m/s}$ et $\lambda = c/f$.
- $\cos a\,\cos b = \tfrac12\left[\cos(a-b)+\cos(a+b)\right]$.
- $P_{\text{dBm}} = 10\log_{10}(P/1\ \text{mW})$.
- Pour une sinusoïde sur $R = 50\ \Omega$ : $P = \dfrac{V_{c}^{2}}{2R}$, où $V_c$ est l'amplitude (tension crête).

***

# Énoncé

## Partie 1 – L'effet Doppler et la fréquence reçue

Un radar émet le signal :

$$V_e(t) = A\cos(2\pi f_e t)$$

Ce signal se réfléchit sur une cible qui s'éloigne à vitesse radiale constante $V$. Sa distance au radar est $L(t) = L_0 + Vt$. Le signal reçu s'écrit :

$$V_r(t) = K A\cos\big(2\pi f_e (t - t_p)\big),\qquad K\ll 1$$

où $t_p$ est le temps de propagation aller-retour. On admet l'approximation quasi-statique $t_p = 2L(t)/c$, valable pour $V \ll c$.

1. Montrer que $f_r = f_e\left(1-\dfrac{2V}{c}\right)$. Identifier la phase constante $\varphi_0$ et donner son expression en fonction de $L_0$ et $\lambda$.
2. Donner la fréquence Doppler $f_d$ en fonction de $f_e$, $V$ et $c$. Quelle est sa signification physique ? Pourquoi un facteur 2 ?
3. Montrer que $f_r$ diminue si la cible s'éloigne et augmente si elle s'approche. Quel est le signe de $V$ dans chaque cas ?
4. Si la cible se déplace avec un angle $\theta$ par rapport à l'axe du radar, que devient $f_d$ ?
5. *(Culture)* Le résultat exact est $f_r = f_e\dfrac{c-V}{c+V}$. Montrer qu'on retrouve la formule du 1 pour $V\ll c$.

## Partie 2 – Fréquence Doppler en fonction de la vitesse

Le radar fonctionne à $f_e = 2{,}45$ GHz.

1. Calculer $\lambda$ et le coefficient $f_d/V$ (en Hz par m/s).
2. Tracer $f_d$ en fonction de $V$ pour $V \in [0\,;\,50]$ m/s (à préparer sous Python ou Excel).
3. Calculer $f_d$ pour : un piéton à 1,5 m/s, un coureur à 4 m/s, une voiture à 50 km/h.
4. Que se passe-t-il quand on augmente ou diminue $f_e$ ? Quel est l'avantage d'un radar à 24 GHz pour détecter des mouvements lents ?
5. Que vaut $f_d$ si la cible est immobile ?

On mesure $f_d$ avec une incertitude absolue $\Delta f$ (par exemple la résolution de la FFT).

    À partir de $V=\dfrac{f_d,c}{2f_e}$, exprimer l'incertitude absolue $\Delta V$ en fonction de $\Delta f$ et de $\lambda$. Dépend-elle de la vitesse mesurée ?

    Application numérique à 2,45 GHz avec $\Delta f=1$ Hz, puis $\Delta f=5$ Hz. Donner les résultats en m/s et en km/h.

    Exprimer l'incertitude relative $\Delta V/V$. La calculer pour un piéton à 1,5 m/s et pour une voiture à 50 km/h, avec $\Delta f=1$ Hz. Conclure.

    Influence de la fréquence d'émission : calculer $\Delta V$ pour $\Delta f=1$ Hz à 915 MHz, 2,45 GHz, 5,8 GHz et 24 GHz. Que se passe-t-il quand $f_e$ augmente ?

    L'oscillateur n'est connu qu'à $\Delta f_e=\pm1$ MHz près autour de 2,45 GHz. Quelle incertitude relative cela ajoute-t-il sur $V$ ? Comparer avec celle due à $\Delta f$. Écrire l'incertitude relative totale.

    Lien avec la durée d'acquisition : si $\Delta f\approx1/T$, quelle durée $T$ faut-il pour atteindre $\Delta V=0{,}1$ m/s à 2,45 GHz ?
## Partie 3 – Le mélangeur

### 3.1 Analyse temporelle

Le mélangeur est idéalement un multiplieur :

$$V_{FI}(t) = K_m\,V_{OL}(t)\,V_{RF}(t)$$

avec $V_{OL}=\alpha V_e$ et $V_{RF}=\beta V_r$. Les coefficients $\alpha$ et $\beta$ sont sans dimension. La bande FI du mélangeur est limitée à 700 MHz.

1. Quelle est l'unité de $K_m$ ?
2. Montrer que, après filtrage par la bande FI :
$$V_{FI}(t) = K_m\,\frac{\alpha\beta K A^{2}}{2}\cos\big(2\pi f_d t + \varphi_0\big)$$
3. Montrer que $f_{FI} = \dfrac{2Vf_e}{c}$. Quelle composante est éliminée par la limite de 700 MHz, et à quelle fréquence ?
4. La cible est immobile. Donner l'expression de $V_{FI}$. Que voit-on à l'oscilloscope ? De combien faut-il déplacer la cible pour passer d'un maximum à un zéro du signal ?
5. La cible s'approche, puis s'éloigne à la même vitesse. Le signal $V_{FI}$ permet-il de distinguer les deux cas ? Que faut-il ajouter à la chaîne pour obtenir le sens de déplacement ?

### 3.2 Analyse spectrale

On donne $f_{OL}=2{,}45$ GHz, $P_{OL}=+7$ dBm et $P_{RF}=-10$ dBm (écho). La perte de conversion du mélangeur est $L_C=8$ dB. La charge est de $50\ \Omega$.

6. Calculer les amplitudes crête $V_{OL}$ et $V_{RF}$.
7. Représenter les spectres OL et RF, avec un zoom autour de 2,45 GHz, pour une cible à 3 m/s qui s'éloigne.
8. Représenter le spectre FI. Donner le niveau du signal FI en dBm et son amplitude crête.

## Partie 4 – Extraction de la vitesse

1. Quelle vitesse correspond à $f_d=100$ Hz ? Donner le résultat en m/s et en km/h.
2. On veut mesurer jusqu'à 50 m/s. Quelle fréquence d'échantillonnage minimale faut-il (Shannon) ?
3. On acquiert le signal pendant une durée $T$. Quelle est la résolution fréquentielle ? Quelle durée faut-il pour une résolution de 1 Hz, et quelle résolution en vitesse cela donne-t-il ?
4. Décrire le traitement qui permet d'obtenir la vitesse à partir de $V_{FI}(t)$ (filtrage, amplification, acquisition, FFT).

## Complément (optionnel) – Surface équivalente radar

Le bilan de liaison radar s'écrit :

$$P_r = \frac{P_e G_e G_r \lambda^{2}\sigma}{(4\pi)^{3}d^{4}}$$

1. Déterminer l'unité de $\sigma$.
2. Calculer $\sigma$ en dBsm (dBm²) pour une sphère de rayon 1 mm, 1 cm et 1 m avec $\sigma=\pi r^2$. À 2,45 GHz, pour lesquels de ces trois cas la formule est-elle valable ? Quelle condition faut-il vérifier ?
3. La SER d'une plaque métallique de surface $S$ en incidence normale est $\sigma = \dfrac{4\pi S^{2}}{\lambda^{2}}$. Calculer $\sigma$ pour une plaque de 20 cm de côté à 2,45 GHz, puis à 2, 8, 12 et 18 GHz.

***

# Corrigé

## Partie 1

**1.** Le temps de propagation aller-retour vaut :

$$t_p(t)=\frac{2L(t)}{c}=\frac{2(L_0+Vt)}{c}$$

On le reporte dans $V_r$ :

$$V_r(t)=KA\cos\left(2\pi f_e\left(1-\frac{2V}{c}\right)t-\frac{4\pi f_eL_0}{c}\right)$$

La fréquence est le coefficient de $2\pi t$ :

$$\boxed{f_r=f_e\left(1-\frac{2V}{c}\right)}$$

La phase constante est :

$$\varphi_0=\frac{4\pi f_eL_0}{c}=\frac{4\pi L_0}{\lambda}$$

**2.** Par définition :

$$f_d=f_e-f_r=\frac{2Vf_e}{c}=\frac{2V}{\lambda}$$

C'est la variation de fréquence due au mouvement de la cible. Le facteur 2 vient du trajet aller-retour : quand la cible recule de $\Delta L$, le chemin parcouru par l'onde augmente de $2\Delta L$.

**3.** Si la cible s'éloigne, $V>0$ et $f_r<f_e$. Si elle s'approche, $V<0$ et $f_r>f_e$. On retrouve le comportement connu de l'effet Doppler : on se rapproche d'une source, donc la fréquence monte.

**4.** Seule la composante radiale compte, donc :

$$f_d=\frac{2V\cos\theta}{\lambda}$$

Pour $\theta=90^\circ$, $f_d=0$ : un mouvement perpendiculaire à l'axe du radar est invisible.

**5.** On a :

$$\frac{c-V}{c+V}=\frac{1-V/c}{1+V/c}\approx\left(1-\frac Vc\right)\left(1-\frac Vc\right)\approx1-\frac{2V}{c}$$

## Partie 2

**1.** La longueur d'onde est $\lambda=\dfrac{3\times10^{8}}{2{,}45\times10^{9}}\approx12{,}2$ cm. Le coefficient est :

$$\frac{f_d}{V}=\frac{2}{\lambda}\approx16{,}3\ \text{Hz/(m/s)}$$

**2.** La courbe est une droite passant par l'origine, de pente 16,3 Hz par m/s. Elle va de 0 à environ 817 Hz pour $V=50$ m/s.

**3.** Résultats :

| Cible | Vitesse | $f_d$ |
|---|---|---|
| Piéton | 1,5 m/s | 24,5 Hz |
| Coureur | 4 m/s | 65,3 Hz |
| Voiture à 50 km/h | 13,9 m/s | 227 Hz |

**4.** $f_d$ est proportionnelle à $f_e$ : augmenter $f_e$ augmente la pente de la droite, et la diminuer la réduit. À 24 GHz, $f_d$ est environ 10 fois plus grande pour la même vitesse, ce qui facilite la mesure de mouvements lents, mais le radar est plus sensible aux pertes atmosphériques.

**5.** Si la cible est immobile, $V=0$ donc $f_d=0$ : il n'y a pas de décalage en fréquence.

## Partie 3

### 3.1 Analyse temporelle

**1.** Comme $V_{FI}=K_mV_{OL}V_{RF}$, on a $[K_m]=\text{V}^{-1}$. Ce n'est donc pas un simple coefficient d'atténuation : c'est un facteur de conversion qui dépend des unités.

**2.** On écrit :

$$V_{OL}=\alpha A\cos(\omega_et),\qquad V_{RF}=\beta KA\cos(\omega_rt-\varphi_0)$$

Le produit donne :

$$V_{FI}=K_m\frac{\alpha\beta KA^2}{2}\Big[\cos\big((\omega_e-\omega_r)t+\varphi_0\big)+\cos\big((\omega_e+\omega_r)t-\varphi_0\big)\Big]$$

La bande FI est limitée à 700 MHz : la composante somme, vers 4,9 GHz, est éliminée. Avec $\omega_e-\omega_r=2\pi f_d$ :

$$\boxed{V_{FI}(t)=K_m\frac{\alpha\beta KA^2}{2}\cos(2\pi f_dt+\varphi_0)}$$

**3.** D'après la partie 1, $f_e-f_r=\dfrac{2Vf_e}{c}$, donc $f_{FI}=|f_r-f_e|=\dfrac{2Vf_e}{c}$. La composante éliminée est à $f_e+f_r\approx4{,}9$ GHz.

**4.** Pour $V=0$ :

$$V_{FI}=K_m\frac{\alpha\beta KA^2}{2}\cos\varphi_0$$

C'est une tension continue, et non un signal nul. Son niveau dépend de $L_0$ : à l'oscilloscope, on voit une ligne horizontale dont le niveau change quand on déplace la cible. On passe d'un maximum à un zéro quand $\Delta\varphi_0=\pi/2$, soit :

$$\Delta L=\frac{\lambda}{8}\approx1{,}5\ \text{cm}$$

**5.** Non. Le signal est le même, à $|f_d|$ près, que la cible s'approche ou s'éloigne, puisqu'on ne mesure que $|f_r-f_e|$. Pour avoir le sens, il faut une détection en quadrature (voies I et Q, avec un déphasage de 90° sur l'OL), qui permet de reconstituer le signe de $f_d$.

### 3.2 Analyse spectrale

**6.** On a $P_{OL}=7$ dBm $=5{,}0$ mW et $P_{RF}=-10$ dBm $=0{,}1$ mW. Avec $V_c=\sqrt{2PR}$ :

$$V_{OL}=\sqrt{2\times5{,}0\times10^{-3}\times50}\approx0{,}71\ \text{V},\qquad V_{RF}=\sqrt{2\times10^{-4}\times50}=0{,}10\ \text{V}$$

**7.** À 3 m/s, $f_d\approx49$ Hz. Le spectre OL est une raie à 2,45 GHz à +7 dBm. Le spectre RF est une raie à $2{,}45\ \text{GHz}-49\ \text{Hz}$ à −10 dBm. L'écart de 49 Hz n'est visible que sur un zoom autour de 2,45 GHz.

**8.** Le spectre FI contient :

- une raie à $f_d\approx49$ Hz, à $P_{FI}=-10-8=-18$ dBm ;
- aucune raie utile à 4,9 GHz, car cette composante est hors de la bande FI de 700 MHz.

L'amplitude correspondante est :

$$V_{FI}=\sqrt{2\times10^{-1.8}\times10^{-3}\times50}\approx40\ \text{mV}$$

## Partie 4

**1.**

$$V=\frac{f_dc}{2f_e}=\frac{100}{16{,}33}\approx6{,}1\ \text{m/s}\approx22\ \text{km/h}$$

**2.** Pour $V_{max}=50$ m/s, $f_{d,max}\approx817$ Hz. Le critère de Shannon donne $f_s>2f_{d,max}\approx1{,}7$ kHz. En pratique, on prend 2 à 5 kHz.

**3.** La résolution fréquentielle est $\Delta f=1/T$. Pour $\Delta f=1$ Hz, il faut $T=1$ s. La résolution en vitesse est alors :

$$\Delta V=\frac{\Delta f}{16{,}33}\approx0{,}06\ \text{m/s}\approx0{,}22\ \text{km/h}$$

**4.** Le traitement se fait en quatre étapes :

1. Filtre passe-haut, pour supprimer la composante continue et les lents dérives ($f\approx0$).
2. Amplification basse fréquence, car le signal FI est de l'ordre de la dizaine de mV.
3. Filtre passe-bas anti-repliement, puis échantillonnage.
4. FFT : on repère la fréquence du pic et on en déduit $V=\dfrac{f_dc}{2f_e}$.

## Complément – SER

**1.** $P_r/P_e$ est sans dimension, donc $[\sigma]=\text{m}^4/\text{m}^2=\text{m}^2$.

**2.** On a $\sigma=\pi r^2$ :

| Rayon | $\sigma$ (m²) | $\sigma$ (dBsm) |
|---|---|---|
| 1 mm | $3{,}1\times10^{-6}$ | −55 |
| 1 cm | $3{,}1\times10^{-4}$ | −35 |
| 1 m | 3,14 | +5 |

La formule $\sigma=\pi r^2$ n'est valable qu'en régime optique, c'est-à-dire pour $r\gg\lambda$. À 2,45 GHz ($\lambda\approx12{,}2$ cm), elle ne vaut donc que pour $r=1$ m. Pour $r=1$ mm et $r=1$ cm, on est en régime de Rayleigh, où $\sigma\propto r^6/\lambda^4$, et les valeurs du tableau surestiment largement la SER réelle.

**3.** Pour $S=(0{,}2)^2=0{,}04\ \text{m}^2$ :

$$\sigma=\frac{4\pi S^{2}}{\lambda^{2}}$$

| $f$ (GHz) | $\lambda$ (cm) | $\sigma$ (m²) | $\sigma$ (dBsm) |
|---|---|---|---|
| 2 | 15,0 | 0,89 | −0,5 |
| 2,45 | 12,2 | 1,34 | +1,3 |
| 8 | 3,75 | 14,3 | +11,6 |
| 12 | 2,5 | 32,2 | +15,1 |
| 18 | 1,67 | 72,4 | +18,6 |

La SER d'une plaque croît comme $f^2$ : à fréquence plus haute, la plaque réfléchit mieux dans la direction normale. Cette formule n'est valable qu'en incidence normale.

***

## Barème indicatif (/20)

| Partie | Points |
|---|---|
| 1 | 5 |
| 2 | 3 |
| 3 | 8 |
| 4 | 4 |

Le complément est facultatif et peut valoir des points bonus.

Cette version corrige les points relevés dans l'analyse : amplitude de l'équation (2), unité de $K_m$, phase $\varphi_0$, ambiguïté du sens, composante somme, validité de $\pi r^2$, et lien tension/puissance. Si vous voulez la même chose en LaTeX ou en PDF, je peux la générer.

---
# Ajout à la partie 2 : incertitude sur la vitesse

La fréquence Doppler est mesurée avec une précision $\Delta f$. L'incertitude sur la vitesse s'en déduit directement. Elle est constante (indépendante de $V$) et inversement proportionnelle à $f_e$.

## Énoncé (à ajouter à la partie 2)

On mesure $f_d$ avec une incertitude absolue $\Delta f$ (par exemple la résolution de la FFT).

6. À partir de $V=\dfrac{f_d\,c}{2f_e}$, exprimer l'incertitude absolue $\Delta V$ en fonction de $\Delta f$ et de $\lambda$. Dépend-elle de la vitesse mesurée ?
7. Application numérique à 2,45 GHz avec $\Delta f=1$ Hz, puis $\Delta f=5$ Hz. Donner les résultats en m/s et en km/h.
8. Exprimer l'incertitude relative $\Delta V/V$. La calculer pour un piéton à 1,5 m/s et pour une voiture à 50 km/h, avec $\Delta f=1$ Hz. Conclure.
9. Influence de la fréquence d'émission : calculer $\Delta V$ pour $\Delta f=1$ Hz à 915 MHz, 2,45 GHz, 5,8 GHz et 24 GHz. Que se passe-t-il quand $f_e$ augmente ?
10. L'oscillateur n'est connu qu'à $\Delta f_e=\pm1$ MHz près autour de 2,45 GHz. Quelle incertitude relative cela ajoute-t-il sur $V$ ? Comparer avec celle due à $\Delta f$. Écrire l'incertitude relative totale.
11. Lien avec la durée d'acquisition : si $\Delta f\approx1/T$, quelle durée $T$ faut-il pour atteindre $\Delta V=0{,}1$ m/s à 2,45 GHz ?

## Corrigé

**6.** La vitesse est proportionnelle à $f_d$, donc :

$$V=\frac{c}{2f_e}f_d=\frac{\lambda}{2}f_d\quad\Rightarrow\quad\boxed{\Delta V=\frac{\lambda}{2}\,\Delta f=\frac{c}{2f_e}\,\Delta f}$$

L'incertitude absolue ne dépend pas de la vitesse. C'est une erreur constante, imposée par la résolution fréquentielle.

**7.** À 2,45 GHz, $\dfrac{\lambda}{2}=\dfrac{0{,}1224}{2}\approx0{,}0612$ m/s par Hz.

| $\Delta f$ | $\Delta V$ (m/s) | $\Delta V$ (km/h) |
|---|---|---|
| 1 Hz | 0,061 | 0,22 |
| 5 Hz | 0,31 | 1,10 |

**8.** L'incertitude relative est :

$$\frac{\Delta V}{V}=\frac{\Delta f}{f_d}$$

Elle augmente donc quand la vitesse diminue.

| Cible | $V$ | $f_d$ | $\Delta V/V$ (avec $\Delta f=1$ Hz) |
|---|---|---|---|
| Piéton | 1,5 m/s | 24,5 Hz | 4,1% |
| Voiture à 50 km/h | 13,9 m/s | 227 Hz | 0,44% |

La mesure est précise à haute vitesse, mais devient mauvaise pour les mouvements lents. À 0,3 m/s ($f_d\approx5$ Hz), l'erreur atteint 20%.

**9.** On applique $\Delta V=\dfrac{c}{2f_e}\Delta f$ avec $\Delta f=1$ Hz :

| $f_e$ | $\lambda/2$ | $\Delta V$ (m/s) | $\Delta V$ (km/h) |
|---|---|---|---|
| 915 MHz | 16,4 cm | 0,164 | 0,59 |
| 2,45 GHz | 6,12 cm | 0,061 | 0,22 |
| 5,8 GHz | 2,59 cm | 0,026 | 0,093 |
| 24 GHz | 6,25 mm | 0,0063 | 0,023 |

À $\Delta f$ fixé, $\Delta V\propto1/f_e$. Plus on monte en fréquence, plus la même résolution en Hz donne une résolution fine en vitesse. À 24 GHz, on a environ 10 fois mieux qu'à 2,45 GHz. C'est cohérent avec la partie 2.4 : la pente $f_d/V=2f_e/c$ est plus grande.

**10.** L'oscillateur intervient dans la conversion $f_d\to V$ :

$$\frac{\Delta V}{V}\bigg|_{f_e}=\frac{\Delta f_e}{f_e}=\frac{10^{6}}{2{,}45\times10^{9}}\approx4\times10^{-4}=0{,}04\ \%$$

Pour 1,5 m/s, cela donne $\Delta V\approx0{,}6$ mm/s, soit environ 100 fois moins que l'erreur due à $\Delta f$ (4,1%). L'incertitude sur $f_e$ est donc négligeable ici. Les deux sources s'ajoutent en quadrature (hypothèse d'erreurs indépendantes) :

$$\frac{\Delta V}{V}=\sqrt{\left(\frac{\Delta f}{f_d}\right)^{2}+\left(\frac{\Delta f_e}{f_e}\right)^{2}}$$

Si la cible n'est pas dans l'axe, il faut ajouter une troisième contribution : $\Delta V/V\ni\tan\theta\,\Delta\theta$.

**11.** On veut $\Delta V=\dfrac{\lambda}{2}\Delta f\le0{,}1$ m/s, soit :

$$\Delta f\le\frac{0{,}1}{0{,}0612}\approx1{,}63\ \text{Hz}\quad\Rightarrow\quad T\ge\frac{1}{\Delta f}\approx0{,}61\ \text{s}$$

Mesurer finement une vitesse demande donc d'observer la cible pendant plus de 0,6 s, avec une vitesse constante sur toute cette durée. Il y a un compromis entre précision de la mesure et réactivité du radar.

## Point pédagogique à souligner

Pour une même fréquence d'émission, la précision relative dépend de la vitesse mesurée, alors que la précision absolue est fixée par la résolution de l'instrument. C'est ce qu'ils retrouveront en TP : la résolution de la FFT de l'oscilloscope ou de la carte d'acquisition fixe l'incertitude sur la vitesse, pas le radar lui-même.
