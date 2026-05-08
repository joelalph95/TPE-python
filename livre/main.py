import tkinter as tk
from tkinter import ttk

from view.viewLivre import *
from view.viewMembre import *
from view.viewEmprunt import *

from model.model import *

from controller.livreController import *
from controller.membreController import *
from controller.empruntController import *


def main():
    root = tk.Tk()
    root.title("Gestion Bibliothèque")
    root.geometry("300x300")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    model = BiblioModel()

    frame_livres = tk.Frame(notebook)
    notebook.add(frame_livres, text="Livres")

    view_livres = LivreView(frame_livres)
    controller_livres = LivreController(model, view_livres)

    frame_membres = tk.Frame(notebook)
    notebook.add(frame_membres, text="Membres")

    view_membres = MembreView(frame_membres)
    controller_membres = MembreController(model, view_membres)

    frame_emprunts = tk.Frame(notebook)
    notebook.add(frame_emprunts, text="Emprunts")

    view_emprunts = EmpruntView(frame_emprunts)
    controller_emprunts = EmpruntController(model, view_emprunts)

    root.mainloop()


if __name__ == "__main__":
    main()
