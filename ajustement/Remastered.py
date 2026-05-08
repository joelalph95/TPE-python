# ajustement_simple.py
import tkinter as tk
from tkinter import ttk, messagebox
import math

# ======================== Calculs ========================
def moyenne(lst):
    return sum(lst) / len(lst)

def reg_lineaire(x, y):
    xm = moyenne(x)
    ym = moyenne(y)
    num = sum((xi - xm)*(yi - ym) for xi, yi in zip(x, y))
    den = sum((xi - xm)**2 for xi in x)
    a = num / den
    b = ym - a * xm
    r = num / math.sqrt(den * sum((yi - ym)**2 for yi in y))
    return a, b, r

def reg_exponentielle(x, y):
    Y = [math.log(yi) for yi in y]
    a, B, r = reg_lineaire(x, Y)
    return math.exp(B), a, r

def reg_logarithmique(x, y):
    X = [math.log(xi) for xi in x]
    a, b, r = reg_lineaire(X, y)
    return a, b, r

# ======================== Application ========================
class AjustementApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ajustement de courbes - Simple & Rapide")
        self.geometry("800x620")
        self.configure(bg="#f4f4f4")
        self.last_data = None
        self.creer_widgets()

    def creer_widgets(self):
        tk.Label(self, text="Ajustement de Courbes", font=("Arial", 20, "bold")).pack(pady=15)

        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="X :", font=("Arial", 11)).grid(row=0, column=0, sticky="w", padx=5)
        self.ent_x = tk.Entry(frame, width=60, font=("Arial", 11))
        self.ent_x.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame, text="Y :", font=("Arial", 11)).grid(row=1, column=0, sticky="w", padx=5)
        self.ent_y = tk.Entry(frame, width=60, font=("Arial", 11))
        self.ent_y.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(frame, text="Type :", font=("Arial", 11)).grid(row=2, column=0, sticky="w", padx=5, pady=10)
        self.combo = ttk.Combobox(frame, values=["Linéaire", "Exponentielle", "Logarithmique"], state="readonly")
        self.combo.current(0)
        self.combo.grid(row=2, column=1, pady=10)

        btns = tk.Frame(self)
        btns.pack(pady=10)
        tk.Button(btns, text="Calculer", bg="#0066cc", fg="white", font=("Arial", 12, "bold"), command=self.calculer).pack(side="left", padx=15)
        tk.Button(btns, text="Voir Graphique", bg="#009900", fg="white", font=("Arial", 12, "bold"), command=self.voir_graph).pack(side="left", padx=15)

        self.resultat = tk.Text(self, height=16, width=90, font=("Consolas", 11))
        self.resultat.pack(pady=10)

    def lire(self):
        try:
            x = [float(i) for i in self.ent_x.get().split(",")]
            y = [float(i) for i in self.ent_y.get().split(",")]
            if len(x) != len(y) or len(x) < 2:
                raise ValueError
            return x, y
        except:
            messagebox.showerror("Erreur", "Données invalides ! Utilise des nombres séparés par des virgules.")
            return None, None

    def calculer(self):
        x, y = self.lire()
        if not x: return

        meth = self.combo.get()
        self.resultat.delete(1.0, tk.END)
        txt = ""

        if meth == "Linéaire":
            a, b, r = reg_lineaire(x, y)
            txt += f"y = {a:.5f} x + {b:.5f}\n"
            ypred = [a*xi + b for xi in x]

        elif meth == "Exponentielle":
            A0, a, r = reg_exponentielle(x, y)
            txt += f"y = {A0:.5f} × e^( {a:.5f} x )\n"
            ypred = [A0 * math.exp(a*xi) for xi in x]

        else:  # Logarithmique
            a, b, r = reg_logarithmique(x, y)
            txt += f"y = {a:.5f} × ln(x) + {b:.5f}\n"
            ypred = [a*math.log(xi) + b for xi in x]

        txt += "\nQuelques points :\n"
        for i in range(min(8, len(x))):
            txt += f"x={x[i]:.3f} → y réel={y[i]:.3f} | prédit={ypred[i]:.3f}\n"

        txt += f"\nCoefficient de corrélation r = {r:.5f}"
        self.resultat.insert(tk.END, txt)

        self.last_data = (x, y, ypred)

    def voir_graph(self):
        if not self.last_data:
            messagebox.showinfo("Info", "Fais d'abord un calcul !")
            return

        x, y, ypred = self.last_data
        win = tk.Toplevel(self)
        win.title("Graphique")
        win.geometry("800x600")

        c = tk.Canvas(win, bg="white")
        c.pack(fill="both", expand=True, padx=20, pady=20)

        marge = 60
        w, h = 720, 480
        xmin, xmax = min(x), max(x)
        ymin, ymax = min(min(y), min(ypred)), max(max(y), max(ypred)) + 0.0001

        def px(v): return marge + (v-xmin)/(xmax-xmin) * (w-2*marge)
        def py(v): return h - marge - (v-ymin)/(ymax-ymin) * (h-2*marge)

        # Points réels
        for xi, yi in zip(x, y):
            c.create_oval(px(xi)-6, py(yi)-6, px(xi)+6, py(yi)+6, fill="#0066ff", outline="navy")

        # Courbe ajustée
        for i in range(len(x)-1):
            c.create_line(px(x[i]), py(ypred[i]), px(x[i+1]), py(ypred[i+1]), fill="red", width=3)

        # Axes
        c.create_line(marge, h-marge, w-marge, h-marge, arrow=tk.LAST, width=2)
        c.create_line(marge, marge, marge, h-marge, arrow=tk.LAST, width=2)