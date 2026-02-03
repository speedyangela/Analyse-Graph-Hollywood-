import pandas as pd
import networkx as nx
from ast import literal_eval
from itertools import combinations

print("--- Démarrage du script ---")

#1. CHARGEMENT DES DONNÉES

try:
    df = pd.read_csv('tmdb_5000_credits.csv')
    print(f"Fichier chargé: {len(df)} films")
except FileNotFoundError:
    print("ERREUR:fichier 'tmdb_5000_credits.csv'introuvable")
    exit()

#2. INITIALISATION DU GRAPHE
G = nx.Graph()

print("Construction du graphe")

#3.
#pr chaque film on crée des liens entre les acteurs
for index, row in df.iterrows():
    try:
        cast_list = literal_eval(row['cast'])
        
        #On garde que les 5 premiers acteurs du film (les rôles principaux)
        # pour éviter d'avoir un graphe trop lourd avec des figurants
        main_actors = [actor['name'] for actor in cast_list[:5]]
        
        
        for actor1, actor2 in combinations(main_actors, 2):
            if G.has_edge(actor1, actor2):
                
                G[actor1][actor2]['weight'] += 1
            else:
                
                G.add_edge(actor1, actor2, weight=1)
                
    except Exception as e:
    
        continue

# 4. RÉSULTATS PRÉLIMINAIRES
print("-" * 30)
print(f"GRAPHE TERMINÉ")
print(f"Nombre d'acteurs (Noeuds) : {G.number_of_nodes()}")
print(f"Nombre de connexions (Arêtes) : {G.number_of_edges()}")
print("-" * 30)

top_connected = sorted(G.degree, key=lambda x: x[1], reverse=True)[:5]

print("TOP 5 des acteurs avec le + de connexions directes:")
for actor, degree in top_connected:
    print(f"- {actor} : connecté à {degree} autres acteurs")

print("-" * 30)