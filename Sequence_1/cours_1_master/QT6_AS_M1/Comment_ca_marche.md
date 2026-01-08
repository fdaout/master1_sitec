# Comment fonctionne le programme d'analyseur de spectre

Ce document explique le fonctionnement du programme `qt6_AS.py`. Il est destiné à des personnes ayant un niveau intermédiaire en Python, mais pas nécessairement de connaissances préalables de la bibliothèque Qt.

## 1. Vue d'ensemble

L'application est une interface graphique (GUI) qui simule un analyseur de spectre RF. Elle permet à l'utilisateur de modifier des paramètres (fréquence centrale, span, etc.) et de visualiser en temps réel l'impact sur le signal analysé.

Le programme est construit avec :
- **Python** : pour la logique générale.
- **PyQt6** : une bibliothèque Python qui permet de créer des interfaces graphiques. Elle fournit les "briques" comme les fenêtres, les boutons, les menus déroulants, etc.
- **Matplotlib** : pour tracer le graphique du spectre.
- **Numpy** : pour les calculs numériques.

La structure du code repose principalement sur une classe, `SpectrumAnalyzerApp`, qui gère à la fois l'interface graphique et la logique de simulation.

## 2. Structure du code : La classe `SpectrumAnalyzerApp`

Tout le fonctionnement de l'application est encapsulé dans la classe `SpectrumAnalyzerApp`. Quand on lance le programme, on crée une instance de cette classe.

### `__init__(self)` : Le constructeur

C'est la fonction qui est appelée en premier lors de la création de l'objet `SpectrumAnalyzerApp`. Son rôle est d'initialiser l'application :

1.  **`super().__init__()`** : Appelle le constructeur de la classe parente `QMainWindow` (la fenêtre principale de l'application).
2.  **Initialisation des variables** : Des variables membres (comme `self.fv`, `self.sif`, etc.) sont créées pour stocker les données de la simulation.
3.  **`self.sig_in_options`** : Un dictionnaire important qui contient les différents signaux d'entrée prédéfinis que l'utilisateur peut choisir.
4.  **`self.init_ui()`** : Cette méthode est appelée pour construire l'interface graphique (voir ci-dessous).
5.  **`self.init_simulation_params()`** : Cette méthode initialise les paramètres de la simulation avec des valeurs par défaut.
6.  **`self.start_sweep(settings_changed=True)`** : Un premier balayage (sweep) est lancé pour afficher un graphique dès le démarrage.

### `init_ui(self)` : Création de l'interface utilisateur

Cette fonction est responsable de la création de tous les éléments graphiques que vous voyez à l'écran.

- **La mise en page (Layout)** : Le code utilise des `QHBoxLayout` (horizontal) et `QVBoxLayout` (vertical) pour organiser les éléments. C'est comme utiliser des boîtes pour ranger et aligner les composants.
- **Les "Widgets"** : Chaque élément interactif est un "widget" PyQt6 :
    - `QLabel` : Pour afficher du texte (les étiquettes).
    - `QDoubleSpinBox` : Pour entrer des nombres (Fréquence Centrale, Span, etc.).
    - `QComboBox` : Pour les menus déroulants (RBW, VBW, etc.).
    - `QPushButton` : Pour les boutons (PRESET).
    - `FigureCanvasQTAgg` : C'est un widget spécial qui permet d'intégrer un graphique Matplotlib directement dans l'interface Qt.

- **Connexion des signaux et des slots (le coeur de l'interactivité)** : C'est le concept le plus important de Qt. Pour chaque widget, on connecte un "signal" (une action de l'utilisateur) à un "slot" (une fonction à exécuter).

  Par exemple, la ligne :
  ```python
  self.fc_spinbox.valueChanged.connect(lambda: self.start_sweep(settings_changed=True))
  ```
  signifie : "Quand la valeur de `fc_spinbox` change (`valueChanged`), exécute la fonction `start_sweep`".

  C'est ainsi que l'application réagit en temps réel : toute modification d'un contrôle par l'utilisateur déclenche un nouveau calcul et une mise à jour du graphique en appelant `start_sweep`.

### `start_sweep(self, ...)` : La logique de simulation

C'est la fonction centrale du programme. Elle est appelée à chaque fois qu'un paramètre est modifié.

Voici ce qu'elle fait, étape par étape :

1.  **Arrête l'animation** : Si une animation de balayage est en cours, elle l'arrête.
2.  **Récupère les valeurs des contrôles** : Elle lit la valeur actuelle de chaque widget de l'interface (la valeur du `QDoubleSpinBox` pour la fréquence, le texte du `QComboBox` pour le RBW, etc.).
3.  **Appelle le moteur de simulation** : Elle appelle la fonction `Spectrum_analyser` (importée du module `simulation_core.py`). C'est cette fonction externe qui effectue tous les calculs complexes de simulation du spectre. On lui passe les paramètres récupérés de l'interface.
4.  **Récupère les résultats** : La fonction `Spectrum_analyser` retourne les données du spectre (`fv` pour les fréquences, `sif` pour les puissances).
5.  **Calcule les marqueurs** : Elle appelle `set_marker` (aussi de `simulation_core.py`) pour déterminer les coordonnées des marqueurs sur le graphique.
6.  **Met à jour le graphique** : Elle utilise Matplotlib pour effacer l'ancien tracé et dessiner le nouveau spectre avec les données fraîches. Elle met aussi à jour les grilles, les étiquettes, etc.
7.  **Relance l'animation** : Elle démarre l'animation du balayage pour le nouveau tracé.

### `animate_sweep(self)` : L'animation du balayage

Pour donner l'impression d'un balayage en temps réel, on n'affiche pas le graphique d'un seul coup. Un `QTimer` (un chronomètre Qt) appelle la fonction `animate_sweep` à intervalles réguliers.

À chaque appel, `animate_sweep` dessine un petit segment supplémentaire de la courbe, donnant l'illusion d'une ligne qui parcourt l'écran, comme sur un véritable analyseur de spectre.

## 3. Le module externe `simulation_core.py`

Le fichier `qt6_AS.py` ne contient pas la science de la simulation. Il se concentre sur l'interface graphique. La logique de traitement du signal est délibérément séparée dans `simulation_core.py`. C'est une bonne pratique de séparer l'interface (la "vue") de la logique métier (le "modèle").

- **`Spectrum_analyser(...)`** : Prend en entrée les paramètres de l'analyseur et le signal d'entrée, et retourne le spectre simulé.
- **`set_marker(...)`** : Une fonction utilitaire pour trouver les points d'intérêt (marqueurs) sur le spectre calculé.

## 4. Point d'entrée de l'application

À la toute fin du fichier, le bloc `if __name__ == '__main__':` est le point de départ standard pour un programme Python.

```python
if __name__ == '__main__':
    app = QApplication(sys.argv) # Crée l'objet application Qt
    ex = SpectrumAnalyzerApp()     # Crée une instance de notre classe principale
    ex.show()                      # Affiche la fenêtre
    sys.exit(app.exec())           # Lance la boucle d'événements
```

La ligne `app.exec()` est cruciale. Elle démarre la "boucle d'événements" de Qt. C'est une boucle infinie qui attend les actions de l'utilisateur (clics de souris, frappes au clavier, etc.) et les distribue aux bons widgets, qui à leur tour déclenchent les fonctions connectées (comme notre `start_sweep`). C'est ce qui maintient l'application en vie et interactive.
