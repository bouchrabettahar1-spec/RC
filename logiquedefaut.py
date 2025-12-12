
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from itertools import chain, combinations


def neg(lit):
    """Retourne la négation d’un littéral"""
    return lit[1:] if lit.startswith('~') else '~' + lit

def powerset(iterable):
    s = list(iterable)
    return chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))

def closure(W, defaults_subset):
    C = set(W)
    for d in defaults_subset:
        C.add(d[2])
    atoms = set(l[1:] if l.startswith('~') else l for l in C)
    for a in atoms:
        if a in C and ('~' + a) in C:
            return None
    return C

def applicable_defaults(closure_set, defaults):
    appl = set()
    for d in defaults:
        prereq, justification, conclusion = d
        if prereq in closure_set and neg(justification) not in closure_set:
            appl.add(d)
    return appl

def compute_extensions(W, defaults):
    ext_closures = []
    for subset in powerset(defaults):
        subset = set(subset)
        C = closure(W, subset)
        if C is None:
            continue
        appl = applicable_defaults(C, defaults)
        if appl == subset:
            ext_closures.append(C)
    unique_ext = []
    for c in ext_closures:
        if c not in unique_ext:
            unique_ext.append(c)
    return unique_ext


class DefaultLogicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Théorie des défauts - Reiter Logic")
        self.root.geometry("700x600")
        self.root.config(bg="#f7f7f7")

        title = tk.Label(root, text="🧠 Théorie des défauts (Default Logic)", 
                         font=("Helvetica", 17, "bold"), bg="#f7f7f7", fg="#2c3e50")
        title.pack(pady=10)

        frame_inputs = tk.Frame(root, bg="#f7f7f7")
        frame_inputs.pack(pady=10)


        tk.Label(frame_inputs, text="Faits W (ex: Q,R):", bg="#f7f7f7").grid(row=0, column=0, sticky="w")
        self.entry_W = tk.Entry(frame_inputs, width=50)
        self.entry_W.grid(row=0, column=1, padx=10, pady=5)

    
        tk.Label(frame_inputs, text="Nombre de défauts:", bg="#f7f7f7").grid(row=1, column=0, sticky="w")
        self.nb_defaults = tk.Spinbox(frame_inputs, from_=1, to=10, width=5, command=self.update_default_entries)
        self.nb_defaults.grid(row=1, column=1, sticky="w")
        
     
        self.defaults_frame = tk.Frame(root, bg="#f7f7f7")
        self.defaults_frame.pack(pady=10)
        self.default_entries = []
        self.update_default_entries()

        btn_frame = tk.Frame(root, bg="#f7f7f7")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Calculer les extensions", command=self.calculate,
                  bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"), padx=10, pady=5).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="🔄 Réinitialiser", command=self.reset,
                  bg="#f39c12", fg="white", font=("Helvetica", 12, "bold"), padx=10, pady=5).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="💾 Exporter", command=self.export_results,
                  bg="#3498db", fg="white", font=("Helvetica", 12, "bold"), padx=10, pady=5).grid(row=0, column=2, padx=5)

    
        tk.Label(root, text="Résultats :", font=("Helvetica", 13, "bold"), bg="#f7f7f7").pack()
        self.text_result = tk.Text(root, height=14, width=80, wrap="word", font=("Consolas", 11))
        self.text_result.pack(padx=10, pady=10)

    def update_default_entries(self):
        for w in self.defaults_frame.winfo_children():
            w.destroy()
        self.default_entries.clear()

        n = int(self.nb_defaults.get())
        for i in range(n):
            row = []
            tk.Label(self.defaults_frame, text=f"d{i+1}:", bg="#f7f7f7").grid(row=i, column=0)
            for j, label in enumerate(["α (prérequis)", "β (justification)", "γ (conclusion)"]):
                tk.Label(self.defaults_frame, text=label, bg="#f7f7f7").grid(row=i, column=1 + 2*j)
                e = tk.Entry(self.defaults_frame, width=10)
                e.grid(row=i, column=2 + 2*j, padx=5, pady=2)
                row.append(e)
            self.default_entries.append(row)

    def calculate(self):
        try:
            W = {x.strip() for x in self.entry_W.get().split(",") if x.strip()}
            defaults = []
            for row in self.default_entries:
                prereq, just, concl = (r.get().strip() for r in row)
                if prereq and just and concl:
                    defaults.append((prereq, just, concl))

            extensions = compute_extensions(W, defaults)
            self.text_result.delete("1.0", tk.END)
            if not extensions:
                self.text_result.insert(tk.END, "Aucune extension trouvée.\n")
            else:
                self.text_result.insert(tk.END, f"Nombre d'extensions trouvées : {len(extensions)}\n\n")
                for i, ext in enumerate(extensions, 1):
                    self.text_result.insert(tk.END, f"Extension E_{i}: {sorted(ext)}\n")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def reset(self):
        """Réinitialise toutes les entrées et la zone de texte."""
        self.entry_W.delete(0, tk.END)
        for row in self.default_entries:
            for e in row:
                e.delete(0, tk.END)
        self.text_result.delete("1.0", tk.END)

    def export_results(self):
        """Enregistre les résultats dans un fichier texte."""
        text = self.text_result.get("1.0", tk.END).strip()
        if not text:
            messagebox.showinfo("Info", "Aucun résultat à exporter.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Fichiers texte", "*.txt")],
                                                 title="Enregistrer le fichier")
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Succès", f"Résultats exportés dans {file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = DefaultLogicApp(root)
    root.mainloop()
