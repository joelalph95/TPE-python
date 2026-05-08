import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

x_lin = np.array([0, 20, 40, 60, 80, 100])
y_lin = np.array([2.4, 2.8, 3.3, 3.8, 4.2, 4.5])

x_exp = np.array([0, 5, 10, 15, 20, 25])
y_exp = np.array([2.0, 2.8, 4.0, 5.7, 8.0, 11.0])

x_log = np.array([1, 5, 10, 15, 20, 25])
y_log = np.array([2.0, 2.8, 4.0, 5.7, 8.0, 11.0])

def regression_lineaire(x, y):
    x_mean = np.mean(x)
    y_mean = np.mean(y)

    a = np.sum((x - x_mean) * (y - y_mean)) / np.sum((x - x_mean) ** 2)
    b = y_mean - a * x_mean

    r = np.corrcoef(x, y)[0, 1]

    return a, b, r

def regression_exponentielle(x, y):
    Y = np.log(y)

    a, B, r = regression_lineaire(x, Y)
    b = np.exp(B)

    return a, b, r

def regression_logarithmique(x, y):
    X = np.log(x)

    a, b, r = regression_lineaire(X, y)

    return a, b, r

def afficher_graphe():
    fig, ax = plt.subplots()
    ax.set_title("Ajustements : linéaire, exponentiel et logarithmique")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    # Ajustement linéaire
    a_lin, b_lin, r_lin = regression_lineaire(x_lin, y_lin)
    x_vals = np.linspace(x_lin.min(), x_lin.max(), 200)
    y_vals_lin = a_lin * x_vals + b_lin

    ax.scatter(x_lin, y_lin, color="blue", label="Données linéaires")
    ax.plot(x_vals, y_vals_lin, color="blue", label=f"Linéaire : y={a_lin:.3f}x+{b_lin:.3f}")

    # Ajustement exponentiel
    a_exp, b_exp, r_exp = regression_exponentielle(x_exp, y_exp)
    x_vals2 = np.linspace(x_exp.min(), x_exp.max(), 200)
    y_vals_exp = b_exp * np.exp(a_exp * x_vals2)

    ax.scatter(x_exp, y_exp, color="green", label="Données exponentielles")
    ax.plot(x_vals2, y_vals_exp, color="green",
            label=f"Exp : y={b_exp:.3f}e^({a_exp:.3f}x)")

    # Ajustement logarithmique
    a_log, b_log, r_log = regression_logarithmique(x_log, y_log)
    x_vals3 = np.linspace(x_log.min(), x_log.max(), 200)
    y_vals_log = a_log * np.log(x_vals3) + b_log

    ax.scatter(x_log, y_log, color="red", label="Données logarithmiques")
    ax.plot(x_vals3, y_vals_log, color="red",
            label=f"Log : y={a_log:.3f} ln(x)+{b_log:.3f}")

    ax.legend()
    plt.show()

def afficher_resultats():
    a1, b1, r1 = regression_lineaire(x_lin, y_lin)
    a2, b2, r2 = regression_exponentielle(x_exp, y_exp)
    a3, b3, r3 = regression_logarithmique(x_log, y_log)

    message = (
        "RÉSULTATS DES AJUSTEMENTS\n\n"
        f"Ajustement linéaire : y = {a1:.4f}x + {b1:.4f}\n"
        f"  → r = {r1:.4f}\n\n"
        f"Ajustement exponentiel : y = {b2:.4f} * e^({a2:.4f}x)\n"
        f"  → r = {r2:.5f}\n\n"
        f"Ajustement logarithmique : y = {a3:.4f} ln(x) + {b3:.4f}\n"
        f"  → r = {r3:.4f}\n\n"
        "Le meilleur modèle est celui dont r est le plus proche de 1."
    )

    messagebox.showinfo("Résultats", message)

root = tk.Tk()
root.title("TPE Python Ajustement")
root.geometry("550x350")
root.config(bg="#dfefff")

titre = tk.Label(root, text="Ajustement",
                 font=("Arial", 16))
titre.pack(pady=20)

btn_resultats = tk.Button(root, text="Afficher les résultats",
                          command=afficher_resultats,
                          width=30, height=2, bg="#58BFE8")
btn_resultats.pack(pady=15)

btn_graphe = tk.Button(root, text="Afficher le graphe",
                       command=afficher_graphe,
                       width=30, height=2, bg="#72E272")
btn_graphe.pack(pady=15)

btn_quitter = tk.Button(root, text="Quitter",
                        command=root.destroy,
                        width=30, height=2, bg="#E94040")
btn_quitter.pack(pady=15)

root.mainloop()