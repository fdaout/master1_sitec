# Procédure d'installation pour l'application d'analyseur de spectre RF sur Ubuntu

Ce document décrit les étapes pour installer et lancer l'application de simulation d'analyseur de spectre RF sur un système d'exploitation Ubuntu.

## 1. Prérequis

Avant de commencer, vous devez avoir installé **Anaconda** ou **Miniconda** sur votre système. Si ce n'est pas le cas, veuillez suivre les instructions d'installation officielles :

- [Installation de Miniconda](https://docs.conda.io/projects/miniconda/en/latest/miniconda-install-linux.html)
- [Installation d'Anaconda](https://docs.anaconda.com/free/anaconda/install/linux/)

## 2. Fichiers du projet

Assurez-vous d'avoir tous les fichiers du projet (`qt6_AS.py`, `environment.yaml`, etc.) dans un même répertoire sur votre ordinateur.

## 3. Création de l'environnement Conda

L'environnement Conda contient toutes les dépendances Python nécessaires pour exécuter l'application.

1.  Ouvrez un terminal.
2.  Naviguez jusqu'au répertoire où se trouvent les fichiers du projet.
    ```bash
    cd /chemin/vers/le/repertoire/du/projet
    ```
3.  Créez l'environnement Conda en utilisant le fichier `environment.yaml`. Cette commande va télécharger et installer toutes les bibliothèques requises.
    ```bash
    conda env create -f environment.yaml
    ```

## 4. Activation de l'environnement Conda

Une fois l'environnement créé, vous devez l'activer pour pouvoir l'utiliser.

```bash
conda activate QT6_AS
```

Le nom de votre terminal devrait maintenant être préfixé par `(QT6_AS)`, indiquant que l'environnement est actif.

## 5. Lancement de l'application

Maintenant que l'environnement est activé, vous pouvez lancer l'application.

```bash
python qt6_AS.py
```

La fenêtre de l'application "Simulateur d'Analyseur de Spectre RF" devrait s'ouvrir.

---

En cas de problème, assurez-vous que toutes les commandes ont été exécutées sans erreur et que l'environnement `QT6_AS` est bien activé.
