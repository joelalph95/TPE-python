import tkinter as tk
from controllers.Commande_controller import *
from controllers.Livreur_controller import *
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime

class Commande_view(tk.Frame):
    def __init__(self, parent, ligne_commande_view):
        super().__init__(parent)
        self.ligne_commande_view = ligne_commande_view
        self.id_selectionne = None
        self._creer_widgets()
        self.charger_livreurs()

    def _creer_widgets(self):
        frame_1 = tk.Frame(self)
        label_client = tk.Label(frame_1, text="ID Client : ")
        label_client.grid(row=0, column=0, padx=5, pady=5)
        self.entry_client = tk.Entry(frame_1, width=30)
        self.entry_client.grid(row=0, column=1, padx=5, pady=5)
        
        label_date = tk.Label(frame_1, text="Date : ")
        label_date.grid(row=1, column=0, padx=5, pady=5)
        self.entry_date = tk.Entry(frame_1, width=30)
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.entry_date.grid(row=1, column=1, padx=5, pady=5)
        
        label_livreur = tk.Label(frame_1, text="Livreur : ")
        label_livreur.grid(row=2, column=0, padx=5, pady=5)
        self.combo_livreur = ttk.Combobox(frame_1, state="readonly", width=27)
        self.combo_livreur.grid(row=2, column=1, padx=5, pady=5)
        
        frame_1.grid(row=0, column=0)

        frame_2 = tk.Frame(self)
        btn_ajouter = tk.Button(frame_2, text="Nouvelle commande", command=self.ajouter_commande)
        btn_ajouter.grid(row=0, column=0, padx=5)
        btn_modifier = tk.Button(frame_2, text="Modifier", command=self.modifier_commande)
        btn_modifier.grid(row=0, column=1, padx=5)
        btn_livrer = tk.Button(frame_2, text="Marquer livrée", command=self.livrer_commande)
        btn_livrer.grid(row=0, column=2, padx=5)
        btn_supprimer = tk.Button(frame_2, text="Supprimer", command=self.supprimer_commande)
        btn_supprimer.grid(row=0, column=3, padx=5)
        frame_2.grid(row=1, column=0, pady=10)

        frame_3 = tk.Frame(self)
        colonnes = ("ID", "ID Client", "Date", "Livrée", "Livreur")
        self.tree_commandes = ttk.Treeview(frame_3, columns=colonnes, show="headings", height=15)
        self.tree_commandes.heading("ID", text="Numéro")
        self.tree_commandes.heading("ID Client", text="ID Client")
        self.tree_commandes.heading("Date", text="Date commande")
        self.tree_commandes.heading("Livrée", text="Statut")
        self.tree_commandes.heading("Livreur", text="Livreur")
        self.tree_commandes.column("ID", width=80, anchor="center")
        self.tree_commandes.column("ID Client", width=100, anchor="center")
        self.tree_commandes.column("Date", width=120, anchor="center")
        self.tree_commandes.column("Livrée", width=100, anchor="center")
        self.tree_commandes.column("Livreur", width=150)
        self.tree_commandes.grid(row=0, column=0)
        
        scrollbar = tk.Scrollbar(frame_3, orient=tk.VERTICAL, command=self.tree_commandes.yview)
        self.tree_commandes.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.tree_commandes.bind("<<TreeviewSelect>>", self._on_tree_select)
        frame_3.grid(row=2, column=0, padx=10, pady=10)

        self.charger_commandes()

    def _on_tree_select(self, event):
        selection = self.tree_commandes.selection()
        if selection:
            item = self.tree_commandes.item(selection[0])
            valeurs = item['values']
            self.id_selectionne = valeurs[0]
            self.entry_client.delete(0, tk.END)
            self.entry_client.insert(0, valeurs[1])
            self.entry_date.delete(0, tk.END)
            self.entry_date.insert(0, valeurs[2])
            # Trouver l'index du livreur
            for i, livreur in enumerate(self.liste_livreurs):
                if livreur[1] == valeurs[4]:
                    self.combo_livreur.current(i)
                    break
        else:
            self.id_selectionne = None

    def charger_livreurs(self):
        self.liste_livreurs = Livreur_controller.lister_livreurs()
        les_noms = []
        for x in self.liste_livreurs:
            les_noms.append(x[1])
        self.combo_livreur['values'] = les_noms

    def charger_commandes(self):
        for ligne in self.tree_commandes.get_children():
            self.tree_commandes.delete(ligne)
        liste_commandes = Commande_controller.lister_commandes()
        for une_commande in liste_commandes:
            statut = "Livrée" if une_commande[3] else "En cours"
            livreur = une_commande[4] if une_commande[4] else "Non assigné"
            self.tree_commandes.insert("", "end", values=(
                une_commande[0],
                une_commande[1],
                une_commande[2],
                statut,
                livreur
            ))

    def ajouter_commande(self):
        id_client = self.entry_client.get()
        index_livreur = self.combo_livreur.current()
        
        id_livreur = None
        if index_livreur != -1:
            id_livreur = self.liste_livreurs[index_livreur][0]
        
        try:
            id_commande = Commande_controller.ajouter_commande(id_client, id_livreur)
            if id_commande:
                messagebox.showinfo("Succès", f"Commande #{id_commande} créée avec succès.")
                self.charger_commandes()
                if self.ligne_commande_view:
                    self.ligne_commande_view.charger_commandes()
                self._vider_champs()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def modifier_commande(self):
        if not hasattr(self, 'id_selectionne') or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner une commande à modifier.")
        else:
            id_client = self.entry_client.get()
            date_commande = self.entry_date.get()
            index_livreur = self.combo_livreur.current()
            
            id_livreur = None
            if index_livreur != -1:
                id_livreur = self.liste_livreurs[index_livreur][0]
            
            try:
                Commande_controller.modifier_commande(self.id_selectionne, id_client, date_commande, 0, id_livreur)
                messagebox.showinfo("Succès", "Commande modifiée avec succès.")
                self.charger_commandes()
                if self.ligne_commande_view:
                    self.ligne_commande_view.charger_commandes()
                self._vider_champs()
                self.id_selectionne = None
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

    def livrer_commande(self):
        if not hasattr(self, 'id_selectionne') or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner une commande à livrer.")
        else:
            try:
                Commande_controller.livrer_commande(self.id_selectionne)
                messagebox.showinfo("Succès", "Commande marquée comme livrée.")
                self.charger_commandes()
                self.id_selectionne = None
            except Exception as e:
                messagebox.showerror("Erreur", str(e))

    def supprimer_commande(self):
        if not hasattr(self, "id_selectionne") or self.id_selectionne is None:
            messagebox.showwarning("Attention", "Veuillez sélectionner une commande à supprimer.")
        else:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cette commande?"):
                try:
                    Commande_controller.supprimer_commande(self.id_selectionne)
                    messagebox.showinfo("Succès", "Commande supprimée avec succès")
                    self.charger_commandes()
                    if self.ligne_commande_view:
                        self.ligne_commande_view.charger_commandes()
                    self._vider_champs()
                except Exception as err:
                    messagebox.showerror("Erreur", str(err))

    def _vider_champs(self):
        self.entry_client.delete(0, tk.END)
        self.entry_date.delete(0, tk.END)
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.combo_livreur.set('')