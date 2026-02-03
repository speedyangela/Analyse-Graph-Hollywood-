import pandas as pd
import networkx as nx
from ast import literal_eval
from itertools import combinations
from pyvis.network import Network
import os

print("--- Étape 2 V2: Analyse et Visu---")

#1: ON RECONSTRUIT LE GRAPHE
print("1.Chargement et reconstruction...")
try:
    df = pd.read_csv('tmdb_5000_credits.csv')
except FileNotFoundError:
    print("Erreur: Fichier csv introuvable.")
    exit()

G = nx.Graph()
for index, row in df.iterrows():
    try:
        cast_list = literal_eval(row['cast'])
        main_actors = [actor['name'] for actor in cast_list[:5]] 
        for actor1, actor2 in combinations(main_actors, 2):
            if G.has_edge(actor1, actor2):
                G[actor1][actor2]['weight'] += 1
            else:
                G.add_edge(actor1, actor2, weight=1)
    except:
        continue

print(f"    Graphe prêt")



# On garde que les 80 acteurs les plus connectés(pour que ce + soit fluide)
degree_dict = dict(G.degree(G.nodes()))
sorted_degree = sorted(degree_dict.items(), key=lambda item: item[1], reverse=True)
top_actors = [actor[0] for actor in sorted_degree[:80]]

H = G.subgraph(top_actors).copy()


for node in H.nodes():
    
    size_value = degree_dict[node] / 2 
    H.nodes[node]['size'] = size_value
    H.nodes[node]['title'] = f"{node} (Connexions: {degree_dict[node]})" 
    H.nodes[node]['group'] = 1 # pr la couleur

# 3: FICHIER HTML

net = Network(height="750px", width="100%", bgcolor="#222222", font_color="white", select_menu=True)
net.from_nx(H)


net.barnes_hut(
    gravity=-4000,          
    central_gravity=0.1,    
    spring_length=200,      
    spring_strength=0.01,  
    damping=0.5,            
)


net.show_buttons(filter_=['physics'])

filename = "graphe_hollywood_v2.html"
net.save_graph(filename)

print(f"\nfichier '{filename}' dispo dans ton dossier.")
