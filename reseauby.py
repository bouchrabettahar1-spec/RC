import itertools
import networkx as nx
import matplotlib.pyplot as plt

P_G = {0:0.9, 1:0.1}
P_R = {0:0.7, 1:0.3}

P_F1 = {
    (1,1):0.95,
    (1,0):0.90,
    (0,1):0.70,
    (0,0):0.05
}

P_T1 = {1:0.99, 0:0.05}

# -----------------------------
#   CALCUL DES PROBABILITÉS
# -----------------------------
# P(G=1 | F=1)
P_F1_total = 0
P_G1_F1 = 0
for g, r in itertools.product([0,1],[0,1]):
    joint = P_G[g] * P_R[r] * P_F1[(g,r)]
    P_F1_total += joint
    if g == 1:
        P_G1_F1 += joint
P_G1_given_F1 = P_G1_F1 / P_F1_total

# P(G=1 | T=1)
P_T1_total = P_T1[1]*P_G[1] + P_T1[0]*P_G[0]
P_G1_T1 = P_T1[1]*P_G[1]
P_G1_given_T1 = P_G1_T1 / P_T1_total

# P(G=1 | F=1 , T=1)
P_F1_T1 = 0
P_G1_F1_T1 = 0
for g,r in itertools.product([0,1],[0,1]):
    joint = P_G[g] * P_R[r] * P_F1[(g,r)] * P_T1[g]
    P_F1_T1 += joint
    if g == 1:
        P_G1_F1_T1 += joint
P_G1_given_F1_T1 = P_G1_F1_T1 / P_F1_T1

# -----------------------------
#   AFFICHAGE DES RÉSULTATS
# -----------------------------
print("P(G=oui | F=oui) =", P_G1_given_F1)
print("P(G=oui | T=oui) =", P_G1_given_T1)
print("P(G=oui | F=oui, T=oui) =", P_G1_given_F1_T1)

# -----------------------------
#   DESSIN DU RÉSEAU BAYÉSIEN
# -----------------------------
G = nx.DiGraph()
G.add_edges_from([('G','F'), ('R','F'), ('G','T')])

pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_size=3000,
        node_color='lightblue', arrowsize=20, font_size=14)

plt.show()