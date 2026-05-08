import tkinter as tk
from controllers.LigneCommande_controller import *
from controllers.Produit_controller import *
from controllers.Commande_controller import *
from tkinter import messagebox
from tkinter import ttk

class LigneCommande_view(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.id_selectionne = None
        self._creer_widgets()
        self.charger_produits()
        self.charger_commandes()

    def _creer_widgets(self):
        frame_1 = tk.Frame(self)
        label_commande = tk.Label(frame_1, text="Commande : ")
        label_commande.grid(row=0, column=0, padx=5, pady=5)
        self.combo_commande = ttk.Combobox(frame_1, state="readonly", width=27)
        self.combo_commande.grid(row=0, column=1, padx=5, pady=5)
        
        label_produit = tk.Label(frame_1, text="Produit : ")
        label_produit.grid(row=1, column=0, padx=5, pady=5)
        self.combo_produit = ttk.Combobox(frame_1, state="readonly", width=27)
        self.combo_produit.grid(row=1, column=1, padx=5, pady=5)
        
        label_quantite = tk.Label(frame_1, text="Quantité : ")
        label_quantite.grid(row=2, column=0, padx=5, pady=5)
        self.entry_quantite = tk.Entry(frame_1, width=30)
        self.entry_quantite.grid(row=2, column=1, padx=5, pady=5)
        
        frame_1.grid(row=0, column=0)

        frame_2 = tk.Frame(self)
        btn_ajouter = tk.Button(frame_2, text="Ajouter", command=self.ajouter_ligne_commande)
        btn_ajouter.grid(row=0, column=0, padx=5)
        btn_modifier = tk.Button(frame_2, text="Modifier", command=self.modifier_ligne_commande)
        btn_modifier.grid(row=0, column=1, padx=5)
        btn_supprimer = tk.Button(frame_2, text="Supprimer", command=self.supprimer_ligne_commande)
        btn_supprimer.grid(row=0, column=2, padx=5)
        frame_2.grid(row=1, column=0, pady=10)

        frame_3 = tk.Frame(self)
        colonnes = ("ID", "Commande", "Produit", "Quantité", "Prix unitaire", "Total")
        self.tree_lignes = ttk.Treeview(frame_3, columns=colonnes, show="headings", height=15)
        self.tree_lignes.heading("ID", text="Numéro")
        self.tree_lignes.heading("Commande", text="ID Commande")
        self.tree_lignes.heading("Produit", text="Produit")
        self.tree_lignes.heading("Quantité", text="Quantité")
        self.tree_lignes.heading("Prix unitaire", text="Prix unitaire")
        self.tree_lignes.heading("Total", text="Total")
        self.tree_lignes.column("ID", width=80, anchor="center")
        self.tree_lignes.column("Commande", width=100, anchor="center")
        self.tree_lignes.column("Produit", width=200)
        self.tree_lignes.column("Quantité", width=80, anchor="center")
        self.tree_lignes.column("Prix unitaire", width=100, anchor="center")
        self.tree_lignes.column("Total", width=100, anchor="center")
        self.tree_lignes.grid(row=0, column=0)
        
        scrollbar = tk.Scrollbar(frame_3, orient=tk.VERTICAL, command=self.tree_lignes.yview)
        self.tree_lignes.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.tree_lignes.bind("<<TreeviewSelect>>", self._on_tree_select)
        frame_3.grid(row=2, column=0, padx=10, pady=10)

        self.charger_lignes_commande()

    def _on_tree_select(self, event):
        selection = self.tree_lignes.selection()
        if selection:
            item = self.tree_lignes.item(selection[0])
            valeurs = item['values']
            self.id_selectionne = valeurs[0]
            # Trouver l'index de la commande
            for i, commande in enumerate(self.liste_commandes):
                if commande[0] == valeurs[1]:
                    self.combo_commande.current(i)
                    break
            # Trouver l'index du produit
            for i, produit in enumerate(self.liste_produits):
                if produit[1] == valeurs[2]:
                    self.combo_produit.current(i)
                    break
            self.entry_quantite.delete(0, tk.END)
            self.entry_quantite.insert(0, valeurs[3])
        else:
            self.id_selectionne = None

    def charger_produits(self):
        self.liste_produits = Produit_controller.lister_produits()
        les_noms = []
        for x in self.liste_produits:
            les_noms.append(x[1])
        self.combo_produit['values'] = les_noms

    def charger_commandes(self):
        self.liste_commandes = Commande_controller.lister_commandes()
        les_ids = []
        for x in self.liste_commandes:
            les_ids.append(x[0])
        self.combo_commande['values'] = les_ids

    def charger_lignes_commande(self):
        for ligne in self.tree_lignes.get_children():
            self.tree_lignes.delete(ligne)
        liste_lignes = LigneCommande_controller.lister_lignes_commande()
        for une_ligne in liste_lignes:
            total = une_ligne[3] * une_ligne[2]  # quantite * prix
            self.tree_lignes.insert("", "end", values=(
                une_ligne[0],
                une_ligne[2],  # id_commande
                une_ligne[1],  # nom_produit
                une_ligne[3],  # quantite
                f"{une_ligne[2]:.2f}",
                f"{total:.2f}"
            ))

    def ajouter_ligne_commande(self):
        index_commande = self.combo_commande.current()
        index_produit = self.combo_produit.current()
        quantite = self.entry_quantite.get()
        
        if index_commande == -1 or index_produit == -1:
            messagebox.showwarning("Attention", "Veuillez sélectionner une commande et un produit.")
        else:
            id_commande = self.liste_commandes[index_commande][0]
            id_produit = self.liste_produits[index_produit][0]
            try:
                LigneCommande_controller.ajouter_ligne_commande(id_produit, id_commande, quantite)
                messagebox.showinfo("Succès", "Ligne de commande ajoutée avec succès.")
                self.charger_lignes_commande()
                self._vider_champs()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

    def modifier_ligne_commande(self):
        if not hasattr(self, 'id_selectionne') or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner une ligne à modifier.")
        else:
            index_commande = self.combo_commande.current()
            index_produit = self.combo_produit.current()
            quantite = self.entry_quantite.get()
            
            if index_commande == -1 or index_produit == -1:
                messagebox.showwarning("Attention", "Veuillez sélectionner une commande et un produit.")
            else:
                id_commande = self.liste_commandes[index_commande][0]
                id_produit = self.liste_produits[index_produit][0]
                try:
                    LigneCommande_controller.modifier_ligne_commande(self.id_selectionne, id_produit, id_commande, quantite)
                    messagebox.showinfo("Succès", "Ligne de commande modifiée avec succès.")
                    self.charger_lignes_commande()
                    self._vider_champs()
                    self.id_selectionne = None
                except Exception as e:
                    messagebox.showerror("Erreur", str(e))

    def supprimer_ligne_commande(self):
        if not hasattr(self, "id_selectionne") or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner une ligne à supprimer.")
        else:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cette ligne de commande?"):
                try:
                    LigneCommande_controller.supprimer_ligne_commande(self.id_selectionne)
                    messagebox.showinfo("Succès", "Ligne de commande supprimée avec succès")
                    self.charger_lignes_commande()
                    self._vider_champs()
                except Exception as err:
                    messagebox.showerror("Erreur", str(err))

    def _vider_champs(self):
        self.combo_commande.set('')
        self.combo_produit.set('')
        self.entry_quantite.delete(0, tk.END)