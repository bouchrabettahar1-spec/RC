import tkinter as tk
from tkinter import messagebox
import networkx as nx
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

worlds = ["w1", "w2", "w3"]
relations = [("w1", "w2"), ("w2", "w3")]
valuation = {"p": {"w2"}}


def holds(world, formula):
    if formula == "p":
        return world in valuation["p"]
    elif formula == "◇p":
        return any(holds(w2, "p") for (w, w2) in relations if w == world)
    elif formula == "□p":
        successors = [w2 for (w, w2) in relations if w == world]
        if not successors:
            return True
        return all(holds(w2, "p") for w2 in successors)
    elif formula == "□◇p":
        successors = [w2 for (w, w2) in relations if w == world]
        if not successors:
            return True
        return all(holds(w2, "◇p") for w2 in successors)
    elif formula == "◇□p":
        return any(holds(w2, "□p") for (w, w2) in relations if w == world)
    else:
        return False


root = tk.Tk()
root.title("Modèle de Kripke Interactif")

G = nx.DiGraph()
G.add_nodes_from(worlds)
G.add_edges_from(relations)
pos = {"w1": (0, 0), "w2": (1, 0), "w3": (2, 0)}

fig, ax = plt.subplots(figsize=(6, 3))
node_colors = ["lightblue"] * len(worlds)
nx.draw(G, pos, with_labels=True, node_size=2000, node_color=node_colors,
        arrows=True, font_size=14, font_weight="bold")

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()
canvas.draw()


frame = tk.Frame(root)
frame.pack(pady=10)

label = tk.Label(frame, text="Entrez une formule (ex: p, ◇p, □p, □◇p):", font=("Arial", 12))
label.pack(side=tk.LEFT, padx=5)

entry = tk.Entry(frame, width=20, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=5)

def repondre():
    formule = entry.get().strip()
    if formule == "":
        messagebox.showwarning("Attention", "Veuillez entrer une formule.")
        return

    reponses = []
    for w in worlds:
        valeur = holds(w, formule)
        reponses.append(f"{w}: {'Vrai ✅' if valeur else 'Faux ❌'}")

    message = f"Résultats pour la formule « {formule} » :\n\n" + "\n".join(reponses)
    messagebox.showinfo("Résultat", message)

button = tk.Button(root, text="Vérifier la formule", command=repondre, font=("Arial", 12, "bold"), bg="lightgreen")
button.pack(pady=10)


root.mainloop()
