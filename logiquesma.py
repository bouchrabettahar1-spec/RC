import tkinter as tk
from tkinter import ttk, messagebox
import networkx as nx
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.lines as mlines


root = tk.Tk()
root.title("Modèle de Kripke Interactif – Ra / Rb / V(p)")


frame_inputs = tk.LabelFrame(root, text="Entrer les données du modèle", padx=10, pady=10)
frame_inputs.pack(padx=10, pady=10)

tk.Label(frame_inputs, text="Relations Rₐ (ex: w1-w2, w1-w1, w2-w2):").grid(row=0, column=0, sticky="w")
entry_Ra = tk.Entry(frame_inputs, width=50)
entry_Ra.insert(0, "w1-w2, w1-w1, w2-w2, w3-w3")
entry_Ra.grid(row=0, column=1)

tk.Label(frame_inputs, text="Relations R_b (ex: w1-w3, w3-w3, w2-w2, w2-w3):").grid(row=1, column=0, sticky="w")
entry_Rb = tk.Entry(frame_inputs, width=50)
entry_Rb.insert(0, "w1-w3, w3-w3, w2-w2, w2-w3")
entry_Rb.grid(row=1, column=1)

tk.Label(frame_inputs, text="V(p) – Mondes où p est vrai (ex: w2, w3):").grid(row=2, column=0, sticky="w")
entry_Vp = tk.Entry(frame_inputs, width=50)
entry_Vp.insert(0, "w2, w3")
entry_Vp.grid(row=2, column=1)


frame_output = tk.Frame(root)
frame_output.pack(padx=10, pady=10)


def afficher_modele():
   
    for widget in frame_output.winfo_children():
        widget.destroy()

    try:
        Ra_text = entry_Ra.get().replace(" ", "")
        Rb_text = entry_Rb.get().replace(" ", "")
        Vp_text = entry_Vp.get().replace(" ", "")

       
        Ra = [tuple(r.split("-")) for r in Ra_text.split(",") if "-" in r]
        Rb = [tuple(r.split("-")) for r in Rb_text.split(",") if "-" in r]
        Vp = set(Vp_text.split(","))

        worlds = sorted({w for pair in Ra + Rb for w in pair})
        relations = {"a": Ra, "b": Rb}
        valuation = {"p": Vp}

       
        invalid = [w for w in Vp if w not in worlds]
        if invalid:
            messagebox.showerror("Erreur", f"Les mondes {invalid} n’existent pas dans le modèle !")
            return

    except Exception as e:
        messagebox.showerror("Erreur", f"Entrée invalide: {e}")
        return

   
    G = nx.DiGraph()
    G.add_nodes_from(worlds)
    pos = {f"w{i+1}": (i, 0) for i in range(len(worlds))}

    fig, ax = plt.subplots(figsize=(6, 3))
    nx.draw_networkx_nodes(G, pos, node_color="lightblue", node_size=2000)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")

   
    nx.draw_networkx_edges(G, pos, edgelist=Ra, edge_color="blue", arrows=True)
    nx.draw_networkx_edges(G, pos, edgelist=Rb, edge_color="red", arrows=True)

    legend_a = mlines.Line2D([], [], color='blue', marker='>', markersize=10, label="Rₐ (A)")
    legend_b = mlines.Line2D([], [], color='red', marker='>', markersize=10, label="R_b (B)")
    plt.legend(handles=[legend_a, legend_b], loc="upper right")
    plt.axis("off")

    canvas = FigureCanvasTkAgg(fig, master=frame_output)
    canvas.get_tk_widget().pack(pady=5)
    canvas.draw()

    label = tk.Label(frame_output, text="Tableau d'interprétation", font=("Arial", 14, "bold"))
    label.pack()

    columns = ("Monde", "p vrai ?", "Ce que A croit possible", "Ce que B croit possible")
    tree = ttk.Treeview(frame_output, columns=columns, show="headings", height=5)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=180, anchor="center")
    tree.pack()

    for w in worlds:
        p_vrai = "✅" if w in valuation["p"] else "❌"
        possibles_a = [w2 for (w1, w2) in relations["a"] if w1 == w]
        possibles_b = [w2 for (w1, w2) in relations["b"] if w1 == w]
        tree.insert("", tk.END, values=(w, p_vrai, ", ".join(possibles_a), ", ".join(possibles_b)))


btn = tk.Button(root, text="Afficher le modèle", command=afficher_modele,
                bg="lightgreen", font=("Arial", 12, "bold"))
btn.pack(pady=10)

root.mainloop()