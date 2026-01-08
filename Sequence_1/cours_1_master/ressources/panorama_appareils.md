# Slides – **Panorama des instruments de mesure en hyperfréquence**  
*(20 minutes – Leçon 1, Partie 2 du plan de cours)*

---

## Slide 1 : Introduction – Pourquoi un « panorama » ?

> *« En hyperfréquence, choisir le bon instrument, c’est déjà résoudre la moitié du problème. »*  
> — **Joel P. Dunsmore**, *Handbook of Microwave Component Measurements*

- À haute fréquence, **aucun instrument universel** ne suffit.
- Chaque outil répond à une **question spécifique** :
  - Quelle est la **puissance** émise ?
  - Comment se comporte mon **filtre** en fréquence ?
  - Quel est le **bruit** ajouté par mon ampli ?
- Objectif de cette section : **identifier rapidement** les instruments clés et leurs **domaines d’application**.

---

## Slide 2 : Les 6 instruments fondamentaux

| Instrument | Symbole usuel | Mesure principale | Domaine typique |
|-----------|----------------|-------------------|------------------|
| **Analyseur de spectre** (SA) | 📡 | Puissance vs fréquence | 100 kHz – 110 GHz |
| **Analyseur de réseau vectoriel** (VNA) | 🔁 | Paramètres $S$ (amplitude + phase) | 1 MHz – 1.5 THz |
| **Générateur de signaux** | 📤 | Signal RF calibré | CW ou modulé |
| **Puissance-mètre** | ⚡ | Puissance moyenne (dBm) | Large bande, précision DC–40 GHz |
| **Oscilloscope à très haute bande passante** | 📈 | Signal temporel | ≥ 20 GHz (mode échantillonnage) |
| **Sonde de champ / champ proche** | 🧲 | Distribution E/H locale | Intégrité de signal, CEM |

> *« Le VNA est l’œil de l’ingénieur RF ; le SA, son oreille. »*  
> — **David M. Pozar**, *Microwave Engineering*

---

## Slide 3 : Analyseur de spectre (Spectrum Analyzer – SA)

![Analyseur de spectre Keysight](https://www.keysight.com/us/en/assets/7018-01152/images/spectrum-analyzer-33500b.jpg)  
*Source : [Keysight – Spectrum Analyzer Basics](https://www.keysight.com/us/en/assets/7018-06864/application-notes/5952-0292.pdf)*

- Mesure **scalaire** : $P(f)$ uniquement (pas de phase).
- Architecture **superhétérodyne** dominante.
- Utilisé pour :
  - Détecter les **harmoniques**,
  - Mesurer le **bruit de phase**,
  - Identifier les **produits d’intermodulation**.

---

## Slide 4 : Analyseur de réseau vectoriel (Vector Network Analyzer – VNA)

![VNA Rohde & Schwarz ZNB](https://www.rohde-schwarz.com/us/products/test-measurement/vector-network-analyzers/znb-series/_productimage_197369/197369-197369-197369-197369.png)  
*Source : [Rohde & Schwarz – VNA Basics](https://www.rohde-schwarz.com/us/applications/vector-network-analyzer-basics-application-note_56280-152444.html)*

- Mesure **vectorielle** : amplitude **et** phase → paramètres $S$.
- Exemples :
  - $S_{11}$ = coefficient de réflexion → **adaptation d’impédance**,
  - $S_{21}$ = transmission → **gain / insertion loss**.
- Indispensable pour :
  - Antennes,
  - Filtres,
  - Amplificateurs.

---

## Slide 5 : Générateur de signaux & Puissance-mètre

### Générateur de signaux
- Source **calibrée** de fréquence et puissance.
- Peut être **CW** (continue) ou **modulée** (QAM, OFDM…).
- Utilisé comme **excitation** pour VNA, SA, ou DUT.

### Puissance-mètre
- Mesure **moyenne** de puissance (thermique ou diode).
- Très **précis** (±0.1 dB) mais **pas fréquentiel**.
- Idéal pour **étalonnage** ou **validation de puissance**.

> *« Le wattmètre hyperfréquence est l’héritier direct du bolomètre de Langley (1881). »*  
> — Histoire des mesures RF, *IEEE Microwave Magazine*, 2018

---

## Slide 6 : Oscilloscope haute fréquence & Sonde de champ

### Oscilloscope à très haute bande passante
- Bande passante ≥ 20 GHz (jusqu’à 110 GHz).
- Mode **échantillonnage** ou **temps réel**.
- Utilisé pour **signaux transitoires**, radar, communications ultrarapides.

### Sonde de champ (champ proche)
- Cartographie locale des champs **E** et **H**.
- Applications :
  - Diagnostic de **fuites RF**,
  - **Compatibilité électromagnétique** (CEM),
  - Caractérisation de **circuits intégrés RF**.

![Sonde de champ](https://www.emcstandards.co.uk/files/near_field_probes.jpg)  
*Source : [EMC Standards – Near Field Probes](https://www.emcstandards.co.uk/near_field_probes.html)*

---

## Slide 7 : Comparaison synthétique – Quand utiliser quoi ?

| Question de mesure | Instrument recommandé |
|--------------------|------------------------|
| « Quelle est la fréquence dominante ? » | **Analyseur de spectre** |
| « Mon antenne est-elle bien adaptée ? » | **VNA** ($S_{11}$) |
| « Quelle puissance délivre mon ampli ? » | **Puissance-mètre** (ou SA avec correction) |
| « Mon filtre atténue-t-il à 5.8 GHz ? » | **VNA** ($S_{21}$) |
| « Y a-t-il des oscillations parasites ? » | **Oscilloscope** haute bande |
| « D’où vient cette émission parasite ? » | **Sonde de champ** |

> *« Un bon ingénieur RF ne possède pas tous les instruments — il sait lesquels il ne peut pas se permettre d’ignorer. »*

---

## Slide 8 : Ressources & lectures complémentaires

- 📘 **Livres** :
  - *Microwave Measurements* – R. Collier & D. Skinner (IET)
  - *Handbook of Microwave Component Measurements* – J. Dunsmore (Keysight Press)
- 🌐 **Guides en ligne** :
  - [Keysight – Spectrum Analyzer Basics (PDF)](https://www.keysight.com/us/en/assets/7018-06864/application-notes/5952-0292.pdf)
  - [Rohde & Schwarz – VNA Application Notes](https://www.rohde-schwarz.com/us/applications/vector-network-analyzer-basics-application-note_56280-152444.html)
- ▶️ **Vidéos** :
  - [w2aew – RF Instrument Tutorials (YouTube)](https://www.youtube.com/user/w2aew)
  - [The Signal Path – VNA Deep Dive](https://www.youtube.com/watch?v=Jk5Vw9VqNqk)

---

> ✅ **À retenir** :  
> Chaque instrument en hyperfréquence est **spécialisé**.  
> La maîtrise du **panorama global** permet de **choisir vite et bien** — et d’éviter les erreurs coûteuses.

*Fin de la section – Prochaine étape : Analyseur de spectre en détail.*
