import tkinter as tk
from controllers.Produit_controller import *
from controllers.Fournisseur_controller import *
from tkinter import messagebox
from tkinter import ttk

class Produit_view(tk.Frame):
    def __init__(self, parent, ligne_commande_view):
        super().__init__(parent)
        self.ligne_commande_view = ligne_commande_view
        self.id_selectionne = None
        self._creer_widgets()
        self.charger_fournisseurs()

    def _creer_widgets(self):
        frame_1 = tk.Frame(self)
        label_nom = tk.Label(frame_1, text="Nom : ")
        label_nom.grid(row=0, column=0, padx=5, pady=5)
        self.entry_nom = tk.Entry(frame_1, width=30)
        self.entry_nom.grid(row=0, column=1, padx=5, pady=5)
        
        label_prix = tk.Label(frame_1, text="Prix : ")
        label_prix.grid(row=1, column=0, padx=5, pady=5)
        self.entry_prix = tk.Entry(frame_1, width=30)
        self.entry_prix.grid(row=1, column=1, padx=5, pady=5)
        
        label_stock = tk.Label(frame_1, text="Stock : ")
        label_stock.grid(row=2, column=0, padx=5, pady=5)
        self.entry_stock = tk.Entry(frame_1, width=30)
        self.entry_stock.grid(row=2, column=1, padx=5, pady=5)
        
        label_fournisseur = tk.Label(frame_1, text="Fournisseur : ")
        label_fournisseur.grid(row=3, column=0, padx=5, pady=5)
        self.combo_fournisseur = ttk.Combobox(frame_1, state="readonly", width=27)
        self.combo_fournisseur.grid(row=3, column=1, padx=5, pady=5)
        
        frame_1.grid(row=0, column=0)

        frame_2 = tk.Frame(self)
        btn_ajouter = tk.Button(frame_2, text="Ajouter", command=self.ajouter_produit)
        btn_ajouter.grid(row=0, column=0, padx=5)
        btn_modifier = tk.Button(frame_2, text="Modifier", command=self.modifier_produit)
        btn_modifier.grid(row=0, column=1, padx=5)
        btn_supprimer = tk.Button(frame_2, text="Supprimer", command=self.supprimer_produit)
        btn_supprimer.grid(row=0, column=2, padx=5)
        frame_2.grid(row=1, column=0, pady=10)

        frame_3 = tk.Frame(self)
        colonnes = ("ID", "Nom", "Prix", "Stock", "Fournisseur")
        self.tree_produits = ttk.Treeview(frame_3, columns=colonnes, show="headings", height=15)
        self.tree_produits.heading("ID", text="Numéro")
        self.tree_produits.heading("Nom", text="Nom du produit")
        self.tree_produits.heading("Prix", text="Prix (Ar)")
        self.tree_produits.heading("Stock", text="Stock")
        self.tree_produits.heading("Fournisseur", text="Fournisseur")
        self.tree_produits.column("ID", width=80, anchor="center")
        self.tree_produits.column("Nom", width=200)
        self.tree_produits.column("Prix", width=100, anchor="center")
        self.tree_produits.column("Stock", width=80, anchor="center")
        self.tree_produits.column("Fournisseur", width=150)
        self.tree_produits.grid(row=0, column=0)
        
        scrollbar = tk.Scrollbar(frame_3, orient=tk.VERTICAL, command=self.tree_produits.yview)
        self.tree_produits.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.tree_produits.bind("<<TreeviewSelect>>", self._on_tree_select)
        frame_3.grid(row=2, column=0, padx=10, pady=10)

        self.charger_produits()

    def _on_tree_select(self, event):
        selection = self.tree_produits.selection()
        if selection:
            item = self.tree_produits.item(selection[0])
            valeurs = item['values']
            self.id_selectionne = valeurs[0]
            self.entry_nom.delete(0, tk.END)
            self.entry_nom.insert(0, valeurs[1])
            self.entry_prix.delete(0, tk.END)
            self.entry_prix.insert(0, valeurs[2])
            self.entry_stock.delete(0, tk.END)
            self.entry_stock.insert(0, valeurs[3])
            # Trouver l'index du fournisseur
            for i, fournisseur in enumerate(self.liste_fournisseurs):
                if fournisseur[1] == valeurs[4]:
                    self.combo_fournisseur.current(i)
                    break
        else:
            self.id_selectionne = None

    def charger_fournisseurs(self):
        self.liste_fournisseurs = Fournisseur_controller.lister_fournisseurs()
        les_noms = []
        for x in self.liste_fournisseurs:
            les_noms.append(x[1])
        self.combo_fournisseur['values'] = les_noms

    def charger_produits(self):
        for ligne in self.tree_produits.get_children():
            self.tree_produits.delete(ligne)
        liste_produits = Produit_controller.lister_produits()
        for un_produit in liste_produits:
            self.tree_produits.insert("", "end", values=(
                un_produit[0],
                un_produit[1],
                f"{un_produit[2]:.2f}",
                un_produit[3],
                un_produit[4]  # nom_fournisseur
            ))

    def ajouter_produit(self):
        nom = self.entry_nom.get()
        prix = self.entry_prix.get()
        stock = self.entry_stock.get()
        index_selectionne = self.combo_fournisseur.current()
        
        if index_selectionne == -1:
            messagebox.showwarning("Attention", "Veuillez sélectionner un fournisseur.")
        else:
            id_fournisseur = self.liste_fournisseurs[index_selectionne][0]
            try:
                Produit_controller.ajouter_produit(nom, prix, stock, id_fournisseur)
                messagebox.showinfo("Succès", "Produit ajouté avec succès.")
                self.charger_produits()
                if self.ligne_commande_view:
                    self.ligne_commande_view.charger_produits()
                self._vider_champs()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

    def modifier_produit(self):
        if not hasattr(self, 'id_selectionne') or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner un produit à modifier.")
        else:
            nom = self.entry_nom.get()
            prix = self.entry_prix.get()
            stock = self.entry_stock.get()
            index_selectionne = self.combo_fournisseur.current()
            
            if index_selectionne == -1:
                messagebox.showwarning("Attention", "Veuillez sélectionner un fournisseur.")
            else:
                id_fournisseur = self.liste_fournisseurs[index_selectionne][0]
                try:
                    Produit_controller.modifier_produit(self.id_selectionne, nom, prix, stock, id_fournisseur)
                    messagebox.showinfo("Succès", "Produit modifié avec succès.")
                    self.charger_produits()
                    if self.ligne_commande_view:
                        self.ligne_commande_view.charger_produits()
                    self._vider_champs()
                    self.id_selectionne = None
                except Exception as e:
                    messagebox.showerror("Erreur", str(e))

    def supprimer_produit(self):
        if not hasattr(self, "id_selectionne") or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner un produit à supprimer.")
        else:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer ce produit?"):
                try:
                    Produit_controller.supprimer_produit(self.id_selectionne)
                    messagebox.showinfo("Succès", "Produit supprimé avec succès")
                    self.charger_produits()
                    if self.ligne_commande_view:
                        self.ligne_commande_view.charger_produits()
                    self._vider_champs()
                except Exception as err:
                    messagebox.showerror("Erreur", str(err))

    def _vider_champs(self):
        self.entry_nom.delete(0, tk.END)
        self.entry_prix.delete(0, tk.END)
        self.entry_stock.delete(0, tk.END)
        self.combo_fournisseur.set('')