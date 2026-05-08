import tkinter as tk
from controllers.Fournisseur_controller import *
from tkinter import messagebox
from tkinter import ttk

class Fournisseur_view(tk.Frame):
    def __init__(self, parent, produit_view):
        super().__init__(parent)
        self.produit_view = produit_view
        self.id_selectionne = None
        self._creer_widgets()

    def _creer_widgets(self):
        frame_1 = tk.Frame(self)
        label_nom = tk.Label(frame_1, text="Nom : ")
        label_nom.grid(row=0, column=0, padx=5, pady=5)
        self.entry_nom = tk.Entry(frame_1, width=30)
        self.entry_nom.grid(row=0, column=1, padx=5, pady=5)
        frame_1.grid(row=0, column=0)

        frame_2 = tk.Frame(self)
        btn_ajouter = tk.Button(frame_2, text="Ajouter", command=self.ajouter_fournisseur)
        btn_ajouter.grid(row=0, column=0, padx=5)
        btn_modifier = tk.Button(frame_2, text="Modifier", command=self.modifier_fournisseur)
        btn_modifier.grid(row=0, column=1, padx=5)
        btn_supprimer = tk.Button(frame_2, text="Supprimer", command=self.supprimer_fournisseur)
        btn_supprimer.grid(row=0, column=2, padx=5)
        frame_2.grid(row=1, column=0, pady=10)

        frame_3 = tk.Frame(self)
        colonnes = ("ID", "Nom")
        self.tree_fournisseurs = ttk.Treeview(frame_3, columns=colonnes, show="headings", height=15)
        self.tree_fournisseurs.heading("ID", text="Numéro")
        self.tree_fournisseurs.heading("Nom", text="Nom du fournisseur")
        self.tree_fournisseurs.column("ID", width=80, anchor="center")
        self.tree_fournisseurs.column("Nom", width=300)
        self.tree_fournisseurs.grid(row=0, column=0)
        
        scrollbar = tk.Scrollbar(frame_3, orient=tk.VERTICAL, command=self.tree_fournisseurs.yview)
        self.tree_fournisseurs.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.tree_fournisseurs.bind("<<TreeviewSelect>>", self._on_tree_select)
        frame_3.grid(row=2, column=0, padx=10, pady=10)

        self.charger_fournisseurs()

    def _on_tree_select(self, event):
        selection = self.tree_fournisseurs.selection()
        if selection:
            item = self.tree_fournisseurs.item(selection[0])
            valeurs = item['values']
            self.id_selectionne = valeurs[0]
            self.entry_nom.delete(0, tk.END)
            self.entry_nom.insert(0, valeurs[1])
        else:
            self.id_selectionne = None

    def charger_fournisseurs(self):
        for ligne in self.tree_fournisseurs.get_children():
            self.tree_fournisseurs.delete(ligne)
        liste_fournisseurs = Fournisseur_controller.lister_fournisseurs()
        for un_fournisseur in liste_fournisseurs:
            self.tree_fournisseurs.insert("", "end", values=(
                un_fournisseur[0],
                un_fournisseur[1]
            ))

    def ajouter_fournisseur(self):
        nom = self.entry_nom.get()
        try:
            Fournisseur_controller.ajouter_fournisseur(nom)
            messagebox.showinfo("Succès", "Fournisseur ajouté avec succès.")
            self.charger_fournisseurs()
            if self.produit_view:
                self.produit_view.charger_fournisseurs()
            self._vider_champs()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def modifier_fournisseur(self):
        if not hasattr(self, 'id_selectionne') or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner un fournisseur à modifier.")
        else:
            nom = self.entry_nom.get()
            try:
                Fournisseur_controller.modifier_fournisseur(self.id_selectionne, nom)
                messagebox.showinfo("Succès", "Fournisseur modifié avec succès.")
                self.charger_fournisseurs()
                if self.produit_view:
                    self.produit_view.charger_fournisseurs()
                self._vider_champs()
                self.id_selectionne = None
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

    def supprimer_fournisseur(self):
        if not hasattr(self, "id_selectionne") or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner un fournisseur à supprimer.")
        else:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer ce fournisseur?"):
                try:
                    Fournisseur_controller.supprimer_fournisseur(self.id_selectionne)
                    messagebox.showinfo("Succès", "Fournisseur supprimé avec succès")
                    self.charger_fournisseurs()
                    if self.produit_view:
                        self.produit_view.charger_fournisseurs()
                    self._vider_champs()
                except Exception as err:
                    messagebox.showerror("Erreur", str(err))

    def _vider_champs(self):
        self.entry_nom.delete(0, tk.END)