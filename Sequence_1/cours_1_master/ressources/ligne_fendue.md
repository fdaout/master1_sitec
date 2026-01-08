ligne fendue

# Mesure du VSWR avec une ligne fendue : une approche historique et technique

> *"La mesure précise des ondes stationnaires a été la clé de voûte du développement des systèmes hyperfréquences au XXe siècle."*  
> — Paul I. Richards, ingénieur en micro-ondes (1914–1978)

## Introduction

La **ligne fendue** (*slotted line*) est un dispositif historique fondamental en hyperfréquence, largement utilisé depuis les années 1940 jusqu’à l’avènement des analyseurs de réseaux vectoriels (VNA). Elle permettait de mesurer le **rapport d’ondes stationnaires** (**VSWR**, *Voltage Standing Wave Ratio*) et d’en déduire l’impédance de charge d’un dispositif sous test (DUT). Ce dispositif, bien que remplacé aujourd’hui par des instruments numériques, reste un excellent outil pédagogique pour comprendre les phénomènes d’ondes stationnaires et de réflexion en ligne de transmission.

---

## Principe physique de la ligne fendue

Une ligne fendue est une **ligne de transmission** (généralement coaxiale ou à guides d’ondes rectangulaires) dans laquelle une **fente longitudinale** a été pratiquée. Cette fente permet d’insérer une **sonde** (petite antenne ou boucle) qui capte la tension électrique le long de la ligne sans perturber significativement le champ électromagnétique.

Lorsqu’une onde incidente rencontre une charge mal adaptée, une **onde réfléchie** se superpose à l’onde incidente, créant un **schéma d’ondes stationnaires** :

$$
V(z) = V^+ e^{-j\beta z} + V^- e^{j\beta z}
$$

où :
- $V^+$ est l’amplitude de l’onde incidente,
- $V^-$ est l’amplitude de l’onde réfléchie,
- $\beta = \frac{2\pi}{\lambda}$ est la constante de propagation,
- $z$ est la position le long de la ligne.

Le **coefficient de réflexion** $\Gamma$ est défini par :

$$
\Gamma = \frac{V^-}{V^+} = |\Gamma| e^{j\theta}
$$

Le **VSWR** est alors donné par :

$$
\text{VSWR} = \frac{1 + |\Gamma|}{1 - |\Gamma|}
$$

---

## Procédure expérimentale de mesure

### 1. Configuration du montage

Le montage typique comprend :
- Un **générateur hyperfréquence** (ex. : klystron ou synthétiseur),
- Une **ligne fendue** terminée par la charge inconnue,
- Une **sonde mobile** couplée à un **détecteur diode**,
- Un **microampèremètre** ou un détecteur logarithmique.

![Schéma d'une ligne fendue](https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/Slotted_line_setup.svg/800px-Slotted_line_setup.svg.png)  
*Figure 1 : Schéma typique d’un banc de mesure avec ligne fendue. Source : [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Slotted_line_setup.svg)*

### 2. Recherche des minima et maxima

On déplace la sonde le long de la fente et on relève les positions $z_{\text{min}}$ et $z_{\text{max}}$ où la tension est minimale et maximale. La distance entre deux minima consécutifs est égale à **$\lambda/2$**.

> *"En mesurant la distance entre deux nœuds de tension, on accède directement à la longueur d’onde guidée — une information cruciale pour calibrer tout système hyperfréquence."*  
> — J. C. Slater, *Microwave Electronics* (1950)

### 3. Calcul du VSWR

Le VSWR est simplement le rapport entre la tension maximale $V_{\text{max}}$ et la tension minimale $V_{\text{min}}$ :

$$
\text{VSWR} = \frac{V_{\text{max}}}{V_{\text{min}}}
$$

Dans la pratique, on utilise un détecteur carré (diode) : la tension mesurée est proportionnelle à $|V(z)|^2$, donc :

$$
\text{VSWR} = \sqrt{\frac{P_{\text{max}}}{P_{\text{min}}}}
$$

où $P$ est la puissance détectée.

### 4. Détermination de l’impédance de charge

Connaissant le VSWR et la position du premier minimum par rapport à la charge, on peut déterminer $\Gamma$ et donc l’impédance de charge $Z_L$ via l’abaque de Smith ou par calcul :

$$
Z_L = Z_0 \frac{1 + \Gamma}{1 - \Gamma}
$$

avec $Z_0$ l’impédance caractéristique de la ligne.

---

## Illustration historique

La ligne fendue a été largement utilisée pendant la **Seconde Guerre mondiale** dans le développement du **radar**. Les laboratoires du MIT (Radiation Laboratory) ont perfectionné cette technique pour caractériser les antennes et les composants hyperfréquences.

![Ligne fendue historique](https://americanhistory.si.edu/collections/object-images/americanhistory_1332319_original.jpg)  
*Figure 2 : Ligne fendue utilisée au MIT Radiation Laboratory dans les années 1940. Source : [Smithsonian National Museum of American History](https://americanhistory.si.edu/)*

---

## Limites et héritage

Bien que précise, la ligne fendue présente des inconvénients :
- **Lenteur** : déplacement manuel de la sonde,
- **Fréquence fixe** : une seule mesure à la fois,
- **Sensibilité aux perturbations** : la fente modifie légèrement le mode de propagation.

Ces limitations ont conduit au développement des **analyseurs de réseaux vectoriels** dans les années 1960–1970, capables de mesurer $\Gamma$ directement sur une large bande de fréquences.

> *"La ligne fendue était l’œil de l’ingénieur hyperfréquence — aujourd’hui remplacée par des algorithmes, mais jamais oubliée."*  
> — David M. Pozar, *Microwave Engineering* (4e éd.)

---

## Conclusion

La mesure du VSWR avec une ligne fendue illustre parfaitement l’interaction entre **théorie des ondes**, **ingénierie de précision** et **histoire de la technologie**. Bien que dépassée technologiquement, elle reste un pilier de la formation en hyperfréquence, car elle rend tangible ce que les équations de Maxwell décrivent de façon abstraite.

---

## Références et ressources

- Pozar, D. M. (2011). *Microwave Engineering* (4th ed.). Wiley.
- Slater, J. C. (1950). *Microwave Electronics*. Van Nostrand.
- MIT Radiation Laboratory Series, Vol. 9: *Waveguide Handbook* (1948).
- [NIST – Historical Microwave Measurement Techniques](https://www.nist.gov/)
- [IEEE History Center – Development of Radar](https://ethw.org/Radar)

> *« Ceux qui ignorent l’histoire des micro-ondes sont condamnés à réinventer la ligne fendue. »*  
> — Adapté de George Santayana
