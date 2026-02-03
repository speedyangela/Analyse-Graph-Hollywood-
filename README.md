# Analyse Topologique et Prédictive de l'Industrie Cinématographique

Ce projet de Data Science applique la théorie des graphes à l'analyse des collaborations au sein de l'industrie cinématographique hollywoodienne. L'objectif est de dépasser l'analyse statistique descriptive traditionnelle pour modéliser la structure relationnelle des castings et développer un outil d'aide à la décision (recommandation de partenaires).

Le projet s'appuie sur le dataset "TMDB 5000 Movie Dataset" et utilise des algorithmes de détection de communautés et de prédiction de liens pour segmenter le marché et identifier des opportunités de collaboration inexploitées.

## Méthodologie et Approche Technique

Le projet est structuré autour de trois axes algorithmiques implémentés en Python :

### 1. Modélisation du Réseau (Graph Modeling)
La base de données relationnelle est convertie en un graphe non-orienté $G = (V, E)$ où :
* **Les nœuds ($V$)** représentent les acteurs (filtrés sur les 5 rôles principaux par film).
* **Les arêtes ($E$)** représentent une collaboration dans un même film.
* **Pondération :** Les arêtes sont pondérées par la fréquence des collaborations.

### 2. Analyse Structurelle et Segmentation
Deux métriques principales sont utilisées pour analyser la topologie du graphe :
* **Centralité d'Intermédiarité (Betweenness Centrality) :** Permet d'identifier les acteurs "passerelles" qui connectent des sous-groupes disjoints du graphe, révélant une influence structurelle indépendante de la popularité brute.
* **Détection de Communautés (Greedy Modularity) :** Algorithme de clustering non-supervisé maximisant la modularité. L'analyse a permis d'isoler 459 communautés d'acteurs distinctes, correspondant à des regroupements par genre, époque ou nationalité.

### 3. Moteur de Recommandation (Link Prediction)
Un système de recommandation de casting a été développé en utilisant le **coefficient de Jaccard**.
Cet indice mesure la similarité des voisinages entre deux nœuds non connectés pour estimer la probabilité d'une collaboration future.
Formule appliquée : $J(A,B) = \frac{|N(A) \cap N(B)|}{|N(A) \cup N(B)|}$

## Stack Technique

* **Langage :** Python 3.9+
* **Modélisation de Graphes :** NetworkX
* **Manipulation de Données :** Pandas, NumPy
* **Visualisation :** PyVis (Rendu HTML interactif basé sur la physique des forces)
* **Algorithmique :** Scipy (pour les calculs d'optimisation sous-jacents)

## Installation et Exécution

### Prérequis
Le projet nécessite l'installation de Python. Les dépendances sont listées ci-dessous.

1. **Cloner le dépôt :**
   ```bash
   git clone  [https://github.com/speedyangela/Analyse-Graph-Hollywood-.git](https://github.com/speedyangela/Analyse-Graph-Hollywood-.git)
   cd Analyse-Graph-Hollywood

2. **Installer les librairies:**
   pip install pandas networkx scipy pyvis

3.**Télécharger les données:** le dataset non inclus dans le repo pour des raisons de taille.
  Télécharger le fichier tmdb_5000_credits.csv depuis Kaggle (TMDB 5000 Movie Dataset).
  Placer le fichier .csv à la racine du projet.

**Utilisation**
python 3_expert_project.py

**Résultats en sortie:**
1. Dans la console: Rapport d'audit du graphe, nombre de communautés détectées et liste des prédictions de casting pour les acteurs principaux.
2. Fichier HTML: Visualisation interactive du réseau. Les nœuds sont colorés selon leur communauté d'appartenance et leur taille est proportionnelle à leur degré de connexion.

**Structure du projet**
1_construction_graphe.py: Script pour la construction initiale du graphe (module de test)
2_analyse_et_visu.py: Module dédié aux calculs de centralité et à la visualisation intermédiaire
3_expert_project.py  Script principal regroupant l'ensemble de la chaîne de traitement (ETL, Analyse, Viz)

