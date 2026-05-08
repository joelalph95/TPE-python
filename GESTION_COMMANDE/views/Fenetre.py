import tkinter as tk
from tkinter import ttk
from views.Fournisseur_view import *
from views.Produit_view import *
from views.Livreur_view import *
from views.Commande_view import *
from views.LigneCommande_view import *

class Fenetre(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestion des Commandes")
        self.geometry("1000x700")
        self._creer_widgets()

    def _creer_widgets(self):
        onglets = ttk.Notebook(self)
        onglets.pack(fill="both", expand=True)
        
        # Créer les vues dans l'ordre pour permettre les références
        self.frame_ligne_commande = LigneCommande_view(onglets)
        self.frame_commande = Commande_view(onglets, self.frame_ligne_commande)
        self.frame_produit = Produit_view(onglets, self.frame_ligne_commande)
        self.frame_livreur = Livreur_view(onglets, self.frame_commande)
        self.frame_fournisseur = Fournisseur_view(onglets, self.frame_produit)
        
        onglets.add(self.frame_fournisseur, text="Fournisseurs")
        onglets.add(self.frame_produit, text="Produits")
        onglets.add(self.frame_livreur, text="Livreurs")
        onglets.add(self.frame_commande, text="Commandes")
        onglets.add(self.frame_ligne_commande, text="Lignes de Commande")