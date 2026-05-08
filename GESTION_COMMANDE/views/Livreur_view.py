import tkinter as tk
from controllers.Livreur_controller import *
from tkinter import messagebox
from tkinter import ttk

class Livreur_view(tk.Frame):
    def __init__(self, parent, commande_view):
        super().__init__(parent)
        self.commande_view = commande_view
        self.id_selectionne = None
        self._creer_widgets()

    def _creer_widgets(self):
        frame_1 = tk.Frame(self)
        label_nom = tk.Label(frame_1, text="Nom : ")
        label_nom.grid(row=0, column=0, padx=5, pady=5)
        self.entry_nom = tk.Entry(frame_1, width=30)
        self.entry_nom.grid(row=0, column=1, padx=5, pady=5)
        
        label_contact = tk.Label(frame_1, text="Contact : ")
        label_contact.grid(row=1, column=0, padx=5, pady=5)
        self.entry_contact = tk.Entry(frame_1, width=30)
        self.entry_contact.grid(row=1, column=1, padx=5, pady=5)
        
        frame_1.grid(row=0, column=0)

        frame_2 = tk.Frame(self)
        btn_ajouter = tk.Button(frame_2, text="Ajouter", command=self.ajouter_livreur)
        btn_ajouter.grid(row=0, column=0, padx=5)
        btn_modifier = tk.Button(frame_2, text="Modifier", command=self.modifier_livreur)
        btn_modifier.grid(row=0, column=1, padx=5)
        btn_supprimer = tk.Button(frame_2, text="Supprimer", command=self.supprimer_livreur)
        btn_supprimer.grid(row=0, column=2, padx=5)
        frame_2.grid(row=1, column=0, pady=10)

        frame_3 = tk.Frame(self)
        colonnes = ("ID", "Nom", "Contact")
        self.tree_livreurs = ttk.Treeview(frame_3, columns=colonnes, show="headings", height=15)
        self.tree_livreurs.heading("ID", text="Numéro")
        self.tree_livreurs.heading("Nom", text="Nom du livreur")
        self.tree_livreurs.heading("Contact", text="Contact")
        self.tree_livreurs.column("ID", width=80, anchor="center")
        self.tree_livreurs.column("Nom", width=200)
        self.tree_livreurs.column("Contact", width=200)
        self.tree_livreurs.grid(row=0, column=0)
        
        scrollbar = tk.Scrollbar(frame_3, orient=tk.VERTICAL, command=self.tree_livreurs.yview)
        self.tree_livreurs.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.tree_livreurs.bind("<<TreeviewSelect>>", self._on_tree_select)
        frame_3.grid(row=2, column=0, padx=10, pady=10)

        self.charger_livreurs()

    def _on_tree_select(self, event):
        selection = self.tree_livreurs.selection()
        if selection:
            item = self.tree_livreurs.item(selection[0])
            valeurs = item['values']
            self.id_selectionne = valeurs[0]
            self.entry_nom.delete(0, tk.END)
            self.entry_nom.insert(0, valeurs[1])
            self.entry_contact.delete(0, tk.END)
            self.entry_contact.insert(0, valeurs[2])
        else:
            self.id_selectionne = None

    def charger_livreurs(self):
        for ligne in self.tree_livreurs.get_children():
            self.tree_livreurs.delete(ligne)
        liste_livreurs = Livreur_controller.lister_livreurs()
        for un_livreur in liste_livreurs:
            self.tree_livreurs.insert("", "end", values=(
                un_livreur[0],
                un_livreur[1],
                un_livreur[2]
            ))

    def ajouter_livreur(self):
        nom = self.entry_nom.get()
        contact = self.entry_contact.get()
        try:
            Livreur_controller.ajouter_livreur(nom, contact)
            messagebox.showinfo("Succès", "Livreur ajouté avec succès.")
            self.charger_livreurs()
            if self.commande_view:
                self.commande_view.charger_livreurs()
            self._vider_champs()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def modifier_livreur(self):
        if not hasattr(self, 'id_selectionne') or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner un livreur à modifier.")
        else:
            nom = self.entry_nom.get()
            contact = self.entry_contact.get()
            try:
                Livreur_controller.modifier_livreur(self.id_selectionne, nom, contact)
                messagebox.showinfo("Succès", "Livreur modifié avec succès.")
                self.charger_livreurs()
                if self.commande_view:
                    self.commande_view.charger_livreurs()
                self._vider_champs()
                self.id_selectionne = None
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

    def supprimer_livreur(self):
        if not hasattr(self, "id_selectionne") or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner un livreur à supprimer.")
        else:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer ce livreur?"):
                try:
                    Livreur_controller.supprimer_livreur(self.id_selectionne)
                    messagebox.showinfo("Succès", "Livreur supprimé avec succès")
                    self.charger_livreurs()
                    if self.commande_view:
                        self.commande_view.charger_livreurs()
                    self._vider_champs()
                except Exception as err:
                    messagebox.showerror("Erreur", str(err))

    def _vider_champs(self):
        self.entry_nom.delete(0, tk.END)
        self.entry_contact.delete(0, tk.END)