import tkinter as tk
from tkinter import ttk, messagebox

# Import des modèles et contrôleurs
from Models.Connexion_base import Connexion_base
from Models.Produit_models import ProduitModel
from Models.Client_models import ClientModel
from Models.Commande_models import CommandeModel
from Models.Livreur_models import LivreurModel
from Models.Fournisseur_models import FournisseurModel

from Controllers.Produit_controllers import ProduitController
from Controllers.Client_controllers import ClientController
from Controllers.Commande_controllers import CommandeController
from Controllers.Livreur_controllers import LivreurController
from Controllers.Fournisseur_controllers import FournisseurController

class ApplicationVenteTk:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des Ventes - Tkinter")
        self.root.geometry("900x600")

        # Initialisation BDD et contrôleurs
        self.bdd = Connexion_base(
            host='localhost',
            user='root',
            password='',
            database='donnees_vente_fictives'
        )
        if not self.bdd.connecter():
            messagebox.showerror("Erreur", "Impossible de se connecter à la base de données")
            self.root.destroy()
            return

        # Modèles et contrôleurs
        self.produit_controller = ProduitController(ProduitModel(self.bdd))
        self.client_controller = ClientController(ClientModel(self.bdd))
        self.commande_controller = CommandeController(CommandeModel(self.bdd))
        self.livreur_controller = LivreurController(LivreurModel(self.bdd))
        self.fournisseur_controller = FournisseurController(FournisseurModel(self.bdd))

        self.create_main_tab()

    def create_main_tab(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True)

        # Onglet unique
        self.main_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.main_frame, text="")

        # Barre de navigation horizontale (flex)
        nav_frame = ttk.Frame(self.main_frame)
        nav_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)

        style = ttk.Style()
        style.configure('Nav.TButton', font=("Arial", 11, "bold"), padding=6)

        ttk.Button(nav_frame, text="Produits", style='Nav.TButton', command=self.show_produits).pack(side=tk.LEFT, padx=5)
        ttk.Button(nav_frame, text="Clients", style='Nav.TButton', command=self.show_clients).pack(side=tk.LEFT, padx=5)
        ttk.Button(nav_frame, text="Commandes", style='Nav.TButton', command=self.show_commandes).pack(side=tk.LEFT, padx=5)
        ttk.Button(nav_frame, text="Livreurs", style='Nav.TButton', command=self.show_livreurs).pack(side=tk.LEFT, padx=5)
        ttk.Button(nav_frame, text="Fournisseurs", style='Nav.TButton', command=self.show_fournisseurs).pack(side=tk.LEFT, padx=5)
        ttk.Button(nav_frame, text="Statistiques", style='Nav.TButton', command=self.show_stats).pack(side=tk.LEFT, padx=5)
        ttk.Button(nav_frame, text="Quitter", style='Nav.TButton', command=self.root.quit).pack(side=tk.RIGHT, padx=5)

        # Zone de contenu
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.show_produits()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.clear_content()
        # Plus de titre principal, la page d'accueil n'affiche rien


    def show_produits(self):
        self.clear_content()
        
        # Tableau des produits (en haut)
        columns = ("id", "nom", "prix", "stock", "fournisseur")
        self.tree_produits = ttk.Treeview(self.content_frame, columns=columns, show="headings", height=15)
        self.tree_produits.heading("id", text="ID")
        self.tree_produits.heading("nom", text="Nom")
        self.tree_produits.heading("prix", text="Prix")
        self.tree_produits.heading("stock", text="Stock")
        self.tree_produits.heading("fournisseur", text="Fournisseur")
        self.tree_produits.column("id", width=50)
        self.tree_produits.column("nom", width=180)
        self.tree_produits.column("prix", width=80)
        self.tree_produits.column("stock", width=80)
        self.tree_produits.column("fournisseur", width=100)
        self.tree_produits.pack(pady=10, fill=tk.BOTH, expand=True)
        self.tree_produits.bind("<<TreeviewSelect>>", self.selection_produit)

        # Boutons CRUD (en bas du tableau)
        button_frame = ttk.Frame(self.content_frame)
        button_frame.pack(pady=5, fill=tk.X)
        ttk.Button(button_frame, text="Ajouter", command=self.toggle_add_produit).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Modifier", command=self.toggle_modif_produit).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Supprimer", command=self.supprimer_produit).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Rafraîchir", command=self.remplir_tableau_produits).pack(side=tk.LEFT, padx=5)

        # Formulaires (en bas, initialement cachés)
        self.form_produit_frame = ttk.LabelFrame(self.content_frame, text="Ajouter un produit")
        self.form_produit_frame.pack(pady=10, fill=tk.X, padx=10)

        ttk.Label(self.form_produit_frame, text="Nom:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_nom_produit = ttk.Entry(self.form_produit_frame, width=20)
        self.entry_nom_produit.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(self.form_produit_frame, text="Prix:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_prix_produit = ttk.Entry(self.form_produit_frame, width=10)
        self.entry_prix_produit.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(self.form_produit_frame, text="Stock:").grid(row=0, column=4, padx=5, pady=2, sticky='e')
        self.entry_stock_produit = ttk.Entry(self.form_produit_frame, width=10)
        self.entry_stock_produit.grid(row=0, column=5, padx=5, pady=2)

        ttk.Label(self.form_produit_frame, text="ID Fournisseur:").grid(row=0, column=6, padx=5, pady=2, sticky='e')
        self.entry_id_fournisseur = ttk.Entry(self.form_produit_frame, width=10)
        self.entry_id_fournisseur.grid(row=0, column=7, padx=5, pady=2)

        ttk.Button(self.form_produit_frame, text="Valider", command=self.ajouter_produit).grid(row=0, column=8, padx=10, pady=2)
        ttk.Button(self.form_produit_frame, text="Annuler", command=self.toggle_add_produit).grid(row=0, column=9, padx=5, pady=2)

        self.modif_produit_frame = ttk.LabelFrame(self.content_frame, text="Modifier le produit sélectionné")
        self.modif_produit_frame.pack(pady=10, fill=tk.X, padx=10)

        ttk.Label(self.modif_produit_frame, text="ID:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_id_modif = ttk.Entry(self.modif_produit_frame, width=8, state='readonly')
        self.entry_id_modif.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(self.modif_produit_frame, text="Nom:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_nom_modif = ttk.Entry(self.modif_produit_frame, width=20)
        self.entry_nom_modif.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(self.modif_produit_frame, text="Prix:").grid(row=0, column=4, padx=5, pady=2, sticky='e')
        self.entry_prix_modif = ttk.Entry(self.modif_produit_frame, width=10)
        self.entry_prix_modif.grid(row=0, column=5, padx=5, pady=2)

        ttk.Label(self.modif_produit_frame, text="Stock:").grid(row=0, column=6, padx=5, pady=2, sticky='e')
        self.entry_stock_modif = ttk.Entry(self.modif_produit_frame, width=10)
        self.entry_stock_modif.grid(row=0, column=7, padx=5, pady=2)

        ttk.Label(self.modif_produit_frame, text="ID Fournisseur:").grid(row=0, column=8, padx=5, pady=2, sticky='e')
        self.entry_fournisseur_modif = ttk.Entry(self.modif_produit_frame, width=10)
        self.entry_fournisseur_modif.grid(row=0, column=9, padx=5, pady=2)

        ttk.Button(self.modif_produit_frame, text="Valider", command=self.modifier_produit).grid(row=0, column=10, padx=10, pady=2)
        ttk.Button(self.modif_produit_frame, text="Annuler", command=self.toggle_modif_produit).grid(row=0, column=11, padx=5, pady=2)

        # Masquer les formulaires par défaut
        self.form_produit_frame.pack_forget()
        self.modif_produit_frame.pack_forget()

        self.remplir_tableau_produits()

    def toggle_add_produit(self):
        if self.form_produit_frame.winfo_viewable():
            self.form_produit_frame.pack_forget()
        else:
            self.form_produit_frame.pack(pady=10, fill=tk.X, padx=10)

    def toggle_modif_produit(self):
        if self.modif_produit_frame.winfo_viewable():
            self.modif_produit_frame.pack_forget()
        else:
            if not self.entry_id_modif.get():
                messagebox.showerror("Erreur", "Veuillez sélectionner un produit dans la liste.")
                return
            self.modif_produit_frame.pack(pady=10, fill=tk.X, padx=10)

    def selection_produit(self, event):
        selected = self.tree_produits.selection()
        if not selected:
            return
        values = self.tree_produits.item(selected[0], 'values')
        self.entry_id_modif.config(state='normal')
        self.entry_id_modif.delete(0, tk.END)
        self.entry_id_modif.insert(0, values[0])
        self.entry_id_modif.config(state='readonly')
        self.entry_nom_modif.delete(0, tk.END)
        self.entry_nom_modif.insert(0, values[1])
        self.entry_prix_modif.delete(0, tk.END)
        self.entry_prix_modif.insert(0, values[2])
        self.entry_stock_modif.delete(0, tk.END)
        self.entry_stock_modif.insert(0, values[3])
        self.entry_fournisseur_modif.delete(0, tk.END)
        self.entry_fournisseur_modif.insert(0, values[4])

    def modifier_produit(self):
        id_produit = self.entry_id_modif.get()
        nom = self.entry_nom_modif.get().strip()
        prix = self.entry_prix_modif.get().strip()
        stock = self.entry_stock_modif.get().strip()
        id_fournisseur = self.entry_fournisseur_modif.get().strip()

        if not id_produit:
            messagebox.showerror("Erreur", "Aucun produit sélectionné.")
            return
        if not nom or not prix or not stock or not id_fournisseur:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return
        try:
            id_produit = int(id_produit)
            prix = int(prix)
            stock = int(stock)
            id_fournisseur = int(id_fournisseur)
        except ValueError:
            messagebox.showerror("Erreur", "Prix, stock et ID fournisseur doivent être des nombres.")
            return

        succes, message = self.produit_controller.modifier_produit(id_produit, nom, prix, stock, id_fournisseur)
        if succes:
            messagebox.showinfo("Succès", message)
            self.remplir_tableau_produits()
        else:
            messagebox.showerror("Erreur", message)

    def supprimer_produit(self):
        id_produit = self.entry_id_modif.get()
        if not id_produit:
            messagebox.showerror("Erreur", "Aucun produit sélectionné.")
            return
        try:
            id_produit = int(id_produit)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer le produit {id_produit} ?"):
            succes, message = self.produit_controller.supprimer_produit(id_produit)
            if succes:
                messagebox.showinfo("Succès", message)
                self.remplir_tableau_produits()
                # Efface le formulaire de modification
                self.entry_id_modif.config(state='normal')
                self.entry_id_modif.delete(0, tk.END)
                self.entry_id_modif.config(state='readonly')
                self.entry_nom_modif.delete(0, tk.END)
                self.entry_prix_modif.delete(0, tk.END)
                self.entry_stock_modif.delete(0, tk.END)
                self.entry_fournisseur_modif.delete(0, tk.END)
            else:
                messagebox.showerror("Erreur", message)

    def ajouter_produit(self):
        nom = self.entry_nom_produit.get().strip()
        prix = self.entry_prix_produit.get().strip()
        stock = self.entry_stock_produit.get().strip()
        id_fournisseur = self.entry_id_fournisseur.get().strip()

        if not nom or not prix or not stock or not id_fournisseur:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return
        try:
            prix = int(prix)
            stock = int(stock)
            id_fournisseur = int(id_fournisseur)
        except ValueError:
            messagebox.showerror("Erreur", "Prix, stock et ID fournisseur doivent être des nombres.")
            return

        succes, message = self.produit_controller.ajouter_produit(nom, prix, stock, id_fournisseur)
        if succes:
            messagebox.showinfo("Succès", message)
            self.entry_nom_produit.delete(0, tk.END)
            self.entry_prix_produit.delete(0, tk.END)
            self.entry_stock_produit.delete(0, tk.END)
            self.entry_id_fournisseur.delete(0, tk.END)
            self.remplir_tableau_produits()
        else:
            messagebox.showerror("Erreur", message)

    def remplir_tableau_produits(self):
        # Efface le tableau
        for row in getattr(self, 'tree_produits', []).get_children():
            self.tree_produits.delete(row)
        # Récupère et affiche les produits
        produits = self.produit_controller.afficher_tous()
        for prod in produits:
            self.tree_produits.insert("", tk.END, values=(prod.id_produit, prod.nom_produit, prod.prix_produit, prod.stock_produit, prod.id_fournisseur))


    def show_clients(self):
        self.clear_content()
        
        # Tableau des clients
        columns = ("id", "nom", "email", "adresse")
        self.tree_clients = ttk.Treeview(self.content_frame, columns=columns, show="headings", height=15)
        self.tree_clients.heading("id", text="ID")
        self.tree_clients.heading("nom", text="Nom")
        self.tree_clients.heading("email", text="Email")
        self.tree_clients.heading("adresse", text="Adresse")
        self.tree_clients.column("id", width=50)
        self.tree_clients.column("nom", width=150)
        self.tree_clients.column("email", width=180)
        self.tree_clients.column("adresse", width=200)
        self.tree_clients.pack(pady=10, fill=tk.BOTH, expand=True)
        self.tree_clients.bind("<<TreeviewSelect>>", self.selection_client)

        # Boutons CRUD
        button_frame = ttk.Frame(self.content_frame)
        button_frame.pack(pady=5, fill=tk.X)
        ttk.Button(button_frame, text="Ajouter", command=self.toggle_add_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Modifier", command=self.toggle_modif_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Supprimer", command=self.supprimer_client).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Rafraîchir", command=self.remplir_tableau_clients).pack(side=tk.LEFT, padx=5)

        # Formulaire d'ajout
        self.form_client_frame = ttk.LabelFrame(self.content_frame, text="Ajouter un client")
        self.form_client_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.form_client_frame, text="Nom:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_nom_client = ttk.Entry(self.form_client_frame, width=20)
        self.entry_nom_client.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.form_client_frame, text="Email:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_email_client = ttk.Entry(self.form_client_frame, width=25)
        self.entry_email_client.grid(row=0, column=3, padx=5, pady=2)
        ttk.Label(self.form_client_frame, text="Adresse:").grid(row=0, column=4, padx=5, pady=2, sticky='e')
        self.entry_adresse_client = ttk.Entry(self.form_client_frame, width=30)
        self.entry_adresse_client.grid(row=0, column=5, padx=5, pady=2)
        ttk.Button(self.form_client_frame, text="Valider", command=self.ajouter_client).grid(row=0, column=6, padx=10, pady=2)
        ttk.Button(self.form_client_frame, text="Annuler", command=self.toggle_add_client).grid(row=0, column=7, padx=5, pady=2)

        # Formulaire de modification
        self.modif_client_frame = ttk.LabelFrame(self.content_frame, text="Modifier le client sélectionné")
        self.modif_client_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.modif_client_frame, text="ID:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_id_client_modif = ttk.Entry(self.modif_client_frame, width=8, state='readonly')
        self.entry_id_client_modif.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.modif_client_frame, text="Nom:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_nom_client_modif = ttk.Entry(self.modif_client_frame, width=20)
        self.entry_nom_client_modif.grid(row=0, column=3, padx=5, pady=2)
        ttk.Label(self.modif_client_frame, text="Email:").grid(row=0, column=4, padx=5, pady=2, sticky='e')
        self.entry_email_client_modif = ttk.Entry(self.modif_client_frame, width=25)
        self.entry_email_client_modif.grid(row=0, column=5, padx=5, pady=2)
        ttk.Label(self.modif_client_frame, text="Adresse:").grid(row=0, column=6, padx=5, pady=2, sticky='e')
        self.entry_adresse_client_modif = ttk.Entry(self.modif_client_frame, width=30)
        self.entry_adresse_client_modif.grid(row=0, column=7, padx=5, pady=2)
        ttk.Button(self.modif_client_frame, text="Valider", command=self.modifier_client).grid(row=0, column=8, padx=10, pady=2)
        ttk.Button(self.modif_client_frame, text="Annuler", command=self.toggle_modif_client).grid(row=0, column=9, padx=5, pady=2)

        self.form_client_frame.pack_forget()
        self.modif_client_frame.pack_forget()
        self.remplir_tableau_clients()

    def toggle_add_client(self):
        if self.form_client_frame.winfo_viewable():
            self.form_client_frame.pack_forget()
        else:
            self.form_client_frame.pack(pady=10, fill=tk.X, padx=10)

    def toggle_modif_client(self):
        if self.modif_client_frame.winfo_viewable():
            self.modif_client_frame.pack_forget()
        else:
            if not self.entry_id_client_modif.get():
                messagebox.showerror("Erreur", "Veuillez sélectionner un client dans la liste.")
                return
            self.modif_client_frame.pack(pady=10, fill=tk.X, padx=10)

    def ajouter_client(self):
        nom = self.entry_nom_client.get().strip()
        email = self.entry_email_client.get().strip()
        adresse = self.entry_adresse_client.get().strip()
        if not nom or not email or not adresse:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return
        succes, message = self.client_controller.ajouter_client(nom, email, adresse)
        if succes:
            messagebox.showinfo("Succès", message)
            self.entry_nom_client.delete(0, tk.END)
            self.entry_email_client.delete(0, tk.END)
            self.entry_adresse_client.delete(0, tk.END)
            self.remplir_tableau_clients()
        else:
            messagebox.showerror("Erreur", message)

    def selection_client(self, event):
        selected = self.tree_clients.selection()
        if not selected:
            return
        values = self.tree_clients.item(selected[0], 'values')
        self.entry_id_client_modif.config(state='normal')
        self.entry_id_client_modif.delete(0, tk.END)
        self.entry_id_client_modif.insert(0, values[0])
        self.entry_id_client_modif.config(state='readonly')
        self.entry_nom_client_modif.delete(0, tk.END)
        self.entry_nom_client_modif.insert(0, values[1])
        self.entry_email_client_modif.delete(0, tk.END)
        self.entry_email_client_modif.insert(0, values[2])
        self.entry_adresse_client_modif.delete(0, tk.END)
        self.entry_adresse_client_modif.insert(0, values[3])

    def modifier_client(self):
        id_client = self.entry_id_client_modif.get()
        nom = self.entry_nom_client_modif.get().strip()
        email = self.entry_email_client_modif.get().strip()
        adresse = self.entry_adresse_client_modif.get().strip()
        if not id_client:
            messagebox.showerror("Erreur", "Aucun client sélectionné.")
            return
        if not nom or not email or not adresse:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return
        try:
            id_client = int(id_client)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        succes, message = self.client_controller.modifier_client(id_client, nom, email, adresse)
        if succes:
            messagebox.showinfo("Succès", message)
            self.remplir_tableau_clients()
        else:
            messagebox.showerror("Erreur", message)

    def supprimer_client(self):
        id_client = self.entry_id_client_modif.get()
        if not id_client:
            messagebox.showerror("Erreur", "Aucun client sélectionné.")
            return
        try:
            id_client = int(id_client)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer le client {id_client} ?"):
            succes, message = self.client_controller.supprimer_client(id_client)
            if succes:
                messagebox.showinfo("Succès", message)
                self.remplir_tableau_clients()
                # Efface le formulaire de modification
                self.entry_id_client_modif.config(state='normal')
                self.entry_id_client_modif.delete(0, tk.END)
                self.entry_id_client_modif.config(state='readonly')
                self.entry_nom_client_modif.delete(0, tk.END)
                self.entry_email_client_modif.delete(0, tk.END)
                self.entry_adresse_client_modif.delete(0, tk.END)
            else:
                messagebox.showerror("Erreur", message)

    def remplir_tableau_clients(self):
        for row in getattr(self, 'tree_clients', []).get_children():
            self.tree_clients.delete(row)
        clients = self.client_controller.afficher_tous()
        for cli in clients:
            self.tree_clients.insert("", tk.END, values=(cli.id_client, cli.nom_client, cli.email_client, cli.adresse_client))


    def show_commandes(self):
        self.clear_content()
        
        # Tableau des commandes
        columns = ("id", "client", "date", "statut", "livreur")
        self.tree_commandes = ttk.Treeview(self.content_frame, columns=columns, show="headings", height=15)
        self.tree_commandes.heading("id", text="ID")
        self.tree_commandes.heading("client", text="Client")
        self.tree_commandes.heading("date", text="Date")
        self.tree_commandes.heading("statut", text="Statut")
        self.tree_commandes.heading("livreur", text="Livreur")
        self.tree_commandes.column("id", width=50)
        self.tree_commandes.column("client", width=80)
        self.tree_commandes.column("date", width=100)
        self.tree_commandes.column("statut", width=80)
        self.tree_commandes.column("livreur", width=80)
        self.tree_commandes.pack(pady=10, fill=tk.BOTH, expand=True)
        self.tree_commandes.bind("<<TreeviewSelect>>", self.selection_commande)

        # Boutons CRUD
        button_frame = ttk.Frame(self.content_frame)
        button_frame.pack(pady=5, fill=tk.X)
        ttk.Button(button_frame, text="Ajouter", command=self.toggle_add_commande).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Modifier", command=self.toggle_modif_commande).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Supprimer", command=self.supprimer_commande).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Rafraîchir", command=self.remplir_tableau_commandes).pack(side=tk.LEFT, padx=5)

        # Formulaire d'ajout
        self.form_commande_frame = ttk.LabelFrame(self.content_frame, text="Créer une commande")
        self.form_commande_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.form_commande_frame, text="ID Client:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_id_client_commande = ttk.Entry(self.form_commande_frame, width=10)
        self.entry_id_client_commande.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.form_commande_frame, text="ID Livreur (optionnel):").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_id_livreur_commande = ttk.Entry(self.form_commande_frame, width=10)
        self.entry_id_livreur_commande.grid(row=0, column=3, padx=5, pady=2)
        ttk.Button(self.form_commande_frame, text="Valider", command=self.ajouter_commande).grid(row=0, column=4, padx=10, pady=2)
        ttk.Button(self.form_commande_frame, text="Annuler", command=self.toggle_add_commande).grid(row=0, column=5, padx=5, pady=2)

        # Formulaire de modification
        self.modif_commande_frame = ttk.LabelFrame(self.content_frame, text="Modifier la commande sélectionnée")
        self.modif_commande_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.modif_commande_frame, text="ID:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_id_commande_modif = ttk.Entry(self.modif_commande_frame, width=8, state='readonly')
        self.entry_id_commande_modif.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.modif_commande_frame, text="ID Client:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_id_client_modif_com = ttk.Entry(self.modif_commande_frame, width=10)
        self.entry_id_client_modif_com.grid(row=0, column=3, padx=5, pady=2)
        ttk.Label(self.modif_commande_frame, text="ID Livreur:").grid(row=0, column=4, padx=5, pady=2, sticky='e')
        self.entry_id_livreur_modif = ttk.Entry(self.modif_commande_frame, width=10)
        self.entry_id_livreur_modif.grid(row=0, column=5, padx=5, pady=2)
        ttk.Label(self.modif_commande_frame, text="Livrée (oui/non):").grid(row=0, column=6, padx=5, pady=2, sticky='e')
        self.entry_livree_modif = ttk.Entry(self.modif_commande_frame, width=8)
        self.entry_livree_modif.grid(row=0, column=7, padx=5, pady=2)
        ttk.Button(self.modif_commande_frame, text="Valider", command=self.modifier_commande).grid(row=0, column=8, padx=10, pady=2)
        ttk.Button(self.modif_commande_frame, text="Annuler", command=self.toggle_modif_commande).grid(row=0, column=9, padx=5, pady=2)

        self.form_commande_frame.pack_forget()
        self.modif_commande_frame.pack_forget()
        self.remplir_tableau_commandes()

    def toggle_add_commande(self):
        if self.form_commande_frame.winfo_viewable():
            self.form_commande_frame.pack_forget()
        else:
            self.form_commande_frame.pack(pady=10, fill=tk.X, padx=10)

    def toggle_modif_commande(self):
        if self.modif_commande_frame.winfo_viewable():
            self.modif_commande_frame.pack_forget()
        else:
            if not self.entry_id_commande_modif.get():
                messagebox.showerror("Erreur", "Veuillez sélectionner une commande dans la liste.")
                return
            self.modif_commande_frame.pack(pady=10, fill=tk.X, padx=10)

    def ajouter_commande(self):
        id_client = self.entry_id_client_commande.get().strip()
        id_livreur = self.entry_id_livreur_commande.get().strip()
        if not id_client:
            messagebox.showerror("Erreur", "L'ID client est obligatoire.")
            return
        try:
            id_client = int(id_client)
            id_livreur = int(id_livreur) if id_livreur else None
        except ValueError:
            messagebox.showerror("Erreur", "ID client et ID livreur doivent être des nombres.")
            return
        succes, message, _ = self.commande_controller.creer_commande(id_client, id_livreur)
        if succes:
            messagebox.showinfo("Succès", message)
            self.entry_id_client_commande.delete(0, tk.END)
            self.entry_id_livreur_commande.delete(0, tk.END)
            self.remplir_tableau_commandes()
        else:
            messagebox.showerror("Erreur", message)

    def selection_commande(self, event):
        selected = self.tree_commandes.selection()
        if not selected:
            return
        values = self.tree_commandes.item(selected[0], 'values')
        self.entry_id_commande_modif.config(state='normal')
        self.entry_id_commande_modif.delete(0, tk.END)
        self.entry_id_commande_modif.insert(0, values[0])
        self.entry_id_commande_modif.config(state='readonly')
        self.entry_id_client_modif.delete(0, tk.END)
        self.entry_id_client_modif.insert(0, values[1])
        self.entry_id_livreur_modif.delete(0, tk.END)
        self.entry_id_livreur_modif.insert(0, values[4])
        self.entry_livree_modif.delete(0, tk.END)
        self.entry_livree_modif.insert(0, "oui" if values[3] == "Livrée" else "non")

    def modifier_commande(self):
        id_commande = self.entry_id_commande_modif.get()
        id_client = self.entry_id_client_modif.get().strip()
        id_livreur = self.entry_id_livreur_modif.get().strip()
        est_livre = self.entry_livree_modif.get().strip().lower()
        if not id_commande:
            messagebox.showerror("Erreur", "Aucune commande sélectionnée.")
            return
        try:
            id_commande = int(id_commande)
            id_client = int(id_client) if id_client else None
            id_livreur = int(id_livreur) if id_livreur else None
            if est_livre == "oui":
                est_livre = True
            elif est_livre == "non":
                est_livre = False
            else:
                est_livre = None
        except ValueError:
            messagebox.showerror("Erreur", "ID client et ID livreur doivent être des nombres.")
            return
        succes, message = self.commande_controller.modifier_commande(id_commande, id_client, id_livreur, est_livre)
        if succes:
            messagebox.showinfo("Succès", message)
            self.remplir_tableau_commandes()
        else:
            messagebox.showerror("Erreur", message)

    def supprimer_commande(self):
        id_commande = self.entry_id_commande_modif.get()
        if not id_commande:
            messagebox.showerror("Erreur", "Aucune commande sélectionnée.")
            return
        try:
            id_commande = int(id_commande)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer la commande {id_commande} ?"):
            succes, message = self.commande_controller.supprimer_commande(id_commande)
            if succes:
                messagebox.showinfo("Succès", message)
                self.remplir_tableau_commandes()
                # Efface le formulaire de modification
                self.entry_id_commande_modif.config(state='normal')
                self.entry_id_commande_modif.delete(0, tk.END)
                self.entry_id_commande_modif.config(state='readonly')
                self.entry_id_client_modif.delete(0, tk.END)
                self.entry_id_livreur_modif.delete(0, tk.END)
                self.entry_livree_modif.delete(0, tk.END)
            else:
                messagebox.showerror("Erreur", message)

    def remplir_tableau_commandes(self):
        for row in getattr(self, 'tree_commandes', []).get_children():
            self.tree_commandes.delete(row)
        commandes = self.commande_controller.afficher_tous()
        for com in commandes:
            statut = "Livrée" if com.est_livre else "En cours"
            livreur = com.id_livreur if com.id_livreur else "-"
            self.tree_commandes.insert("", tk.END, values=(com.id_commande, com.id_client, com.date_commande, statut, livreur))

    def show_livreurs(self):
        self.clear_content()
        
        # Tableau des livreurs
        columns = ("id", "nom", "contact")
        self.tree_livreurs = ttk.Treeview(self.content_frame, columns=columns, show="headings", height=15)
        self.tree_livreurs.heading("id", text="ID")
        self.tree_livreurs.heading("nom", text="Nom")
        self.tree_livreurs.heading("contact", text="Contact")
        self.tree_livreurs.column("id", width=50)
        self.tree_livreurs.column("nom", width=150)
        self.tree_livreurs.column("contact", width=150)
        self.tree_livreurs.pack(pady=10, fill=tk.BOTH, expand=True)
        self.tree_livreurs.bind("<<TreeviewSelect>>", self.selection_livreur)

        # Boutons CRUD
        button_frame = ttk.Frame(self.content_frame)
        button_frame.pack(pady=5, fill=tk.X)
        ttk.Button(button_frame, text="Ajouter", command=self.toggle_add_livreur).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Modifier", command=self.toggle_modif_livreur).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Supprimer", command=self.supprimer_livreur).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Rafraîchir", command=self.remplir_tableau_livreurs).pack(side=tk.LEFT, padx=5)

        # Formulaire d'ajout
        self.form_livreur_frame = ttk.LabelFrame(self.content_frame, text="Créer un livreur")
        self.form_livreur_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.form_livreur_frame, text="Nom:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_nom_livreur = ttk.Entry(self.form_livreur_frame, width=30)
        self.entry_nom_livreur.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.form_livreur_frame, text="Contact:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_contact_livreur = ttk.Entry(self.form_livreur_frame, width=30)
        self.entry_contact_livreur.grid(row=0, column=3, padx=5, pady=2)
        ttk.Button(self.form_livreur_frame, text="Valider", command=self.ajouter_livreur).grid(row=0, column=4, padx=10, pady=2)
        ttk.Button(self.form_livreur_frame, text="Annuler", command=self.toggle_add_livreur).grid(row=0, column=5, padx=5, pady=2)

        # Formulaire de modification
        self.modif_livreur_frame = ttk.LabelFrame(self.content_frame, text="Modifier le livreur sélectionné")
        self.modif_livreur_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.modif_livreur_frame, text="ID:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_id_livreur_modif = ttk.Entry(self.modif_livreur_frame, width=8, state='readonly')
        self.entry_id_livreur_modif.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.modif_livreur_frame, text="Nom:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_nom_livreur_modif = ttk.Entry(self.modif_livreur_frame, width=30)
        self.entry_nom_livreur_modif.grid(row=0, column=3, padx=5, pady=2)
        ttk.Label(self.modif_livreur_frame, text="Contact:").grid(row=0, column=4, padx=5, pady=2, sticky='e')
        self.entry_contact_livreur_modif = ttk.Entry(self.modif_livreur_frame, width=30)
        self.entry_contact_livreur_modif.grid(row=0, column=5, padx=5, pady=2)
        ttk.Button(self.modif_livreur_frame, text="Valider", command=self.modifier_livreur).grid(row=0, column=6, padx=10, pady=2)
        ttk.Button(self.modif_livreur_frame, text="Annuler", command=self.toggle_modif_livreur).grid(row=0, column=7, padx=5, pady=2)

        self.form_livreur_frame.pack_forget()
        self.modif_livreur_frame.pack_forget()
        self.remplir_tableau_livreurs()

    def toggle_add_livreur(self):
        if self.form_livreur_frame.winfo_viewable():
            self.form_livreur_frame.pack_forget()
        else:
            self.form_livreur_frame.pack(pady=10, fill=tk.X, padx=10)

    def toggle_modif_livreur(self):
        if self.modif_livreur_frame.winfo_viewable():
            self.modif_livreur_frame.pack_forget()
        else:
            if not self.entry_id_livreur_modif.get():
                messagebox.showerror("Erreur", "Veuillez sélectionner un livreur dans la liste.")
                return
            self.modif_livreur_frame.pack(pady=10, fill=tk.X, padx=10)

    def remplir_tableau_livreurs(self):
        for row in getattr(self, 'tree_livreurs', []).get_children():
            self.tree_livreurs.delete(row)
        livreurs = self.livreur_controller.afficher_tous()
        for liv in livreurs:
            self.tree_livreurs.insert("", tk.END, values=(liv.id_livreur, liv.nom_livreur, liv.contact_livreur))

    def ajouter_livreur(self):
        nom = self.entry_nom_livreur.get().strip()
        contact = self.entry_contact_livreur.get().strip()
        if not nom or not contact:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return
        succes, message = self.livreur_controller.ajouter_livreur(nom, contact)
        if succes:
            messagebox.showinfo("Succès", message)
            self.entry_nom_livreur.delete(0, tk.END)
            self.entry_contact_livreur.delete(0, tk.END)
            self.remplir_tableau_livreurs()
        else:
            messagebox.showerror("Erreur", message)

    def selection_livreur(self, event):
        selected = self.tree_livreurs.selection()
        if not selected:
            return
        values = self.tree_livreurs.item(selected[0], 'values')
        self.entry_id_livreur_modif.config(state='normal')
        self.entry_id_livreur_modif.delete(0, tk.END)
        self.entry_id_livreur_modif.insert(0, values[0])
        self.entry_id_livreur_modif.config(state='readonly')
        self.entry_nom_livreur_modif.delete(0, tk.END)
        self.entry_nom_livreur_modif.insert(0, values[1])
        self.entry_contact_livreur_modif.delete(0, tk.END)
        self.entry_contact_livreur_modif.insert(0, values[2])

    def modifier_livreur(self):
        id_livreur = self.entry_id_livreur_modif.get()
        nom = self.entry_nom_livreur_modif.get().strip()
        contact = self.entry_contact_livreur_modif.get().strip()
        if not id_livreur:
            messagebox.showerror("Erreur", "Aucun livreur sélectionné.")
            return
        if not nom or not contact:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return
        try:
            id_livreur = int(id_livreur)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        succes, message = self.livreur_controller.modifier_livreur(id_livreur, nom, contact)
        if succes:
            messagebox.showinfo("Succès", message)
            self.remplir_tableau_livreurs()
        else:
            messagebox.showerror("Erreur", message)

    def supprimer_livreur(self):
        id_livreur = self.entry_id_livreur_modif.get()
        if not id_livreur:
            messagebox.showerror("Erreur", "Aucun livreur sélectionné.")
            return
        try:
            id_livreur = int(id_livreur)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer le livreur {id_livreur} ?"):
            succes, message = self.livreur_controller.supprimer_livreur(id_livreur)
            if succes:
                messagebox.showinfo("Succès", message)
                self.remplir_tableau_livreurs()
                self.entry_id_livreur_modif.config(state='normal')
                self.entry_id_livreur_modif.delete(0, tk.END)
                self.entry_id_livreur_modif.config(state='readonly')
                self.entry_nom_livreur_modif.delete(0, tk.END)
                self.entry_contact_livreur_modif.delete(0, tk.END)
            else:
                messagebox.showerror("Erreur", message)

    def show_fournisseurs(self):
        self.clear_content()
        
        # Tableau des fournisseurs
        columns = ("id", "nom")
        self.tree_fournisseurs = ttk.Treeview(self.content_frame, columns=columns, show="headings", height=15)
        self.tree_fournisseurs.heading("id", text="ID")
        self.tree_fournisseurs.heading("nom", text="Nom")
        self.tree_fournisseurs.column("id", width=50)
        self.tree_fournisseurs.column("nom", width=250)
        self.tree_fournisseurs.pack(pady=10, fill=tk.BOTH, expand=True)
        self.tree_fournisseurs.bind("<<TreeviewSelect>>", self.selection_fournisseur)

        # Boutons CRUD
        button_frame = ttk.Frame(self.content_frame)
        button_frame.pack(pady=5, fill=tk.X)
        ttk.Button(button_frame, text="Ajouter", command=self.toggle_add_fournisseur).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Modifier", command=self.toggle_modif_fournisseur).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Supprimer", command=self.supprimer_fournisseur).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Rafraîchir", command=self.remplir_tableau_fournisseurs).pack(side=tk.LEFT, padx=5)

        # Formulaire d'ajout
        self.form_fournisseur_frame = ttk.LabelFrame(self.content_frame, text="Créer un fournisseur")
        self.form_fournisseur_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.form_fournisseur_frame, text="Nom:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_nom_fournisseur = ttk.Entry(self.form_fournisseur_frame, width=30)
        self.entry_nom_fournisseur.grid(row=0, column=1, padx=5, pady=2)
        ttk.Button(self.form_fournisseur_frame, text="Valider", command=self.ajouter_fournisseur).grid(row=0, column=2, padx=10, pady=2)
        ttk.Button(self.form_fournisseur_frame, text="Annuler", command=self.toggle_add_fournisseur).grid(row=0, column=3, padx=5, pady=2)

        # Formulaire de modification
        self.modif_fournisseur_frame = ttk.LabelFrame(self.content_frame, text="Modifier le fournisseur sélectionné")
        self.modif_fournisseur_frame.pack(pady=10, fill=tk.X, padx=10)
        ttk.Label(self.modif_fournisseur_frame, text="ID:").grid(row=0, column=0, padx=5, pady=2, sticky='e')
        self.entry_id_fournisseur_modif = ttk.Entry(self.modif_fournisseur_frame, width=8, state='readonly')
        self.entry_id_fournisseur_modif.grid(row=0, column=1, padx=5, pady=2)
        ttk.Label(self.modif_fournisseur_frame, text="Nom:").grid(row=0, column=2, padx=5, pady=2, sticky='e')
        self.entry_nom_fournisseur_modif = ttk.Entry(self.modif_fournisseur_frame, width=30)
        self.entry_nom_fournisseur_modif.grid(row=0, column=3, padx=5, pady=2)
        ttk.Button(self.modif_fournisseur_frame, text="Valider", command=self.modifier_fournisseur).grid(row=0, column=4, padx=10, pady=2)
        ttk.Button(self.modif_fournisseur_frame, text="Annuler", command=self.toggle_modif_fournisseur).grid(row=0, column=5, padx=5, pady=2)

        self.form_fournisseur_frame.pack_forget()
        self.modif_fournisseur_frame.pack_forget()
        self.remplir_tableau_fournisseurs()

    def toggle_add_fournisseur(self):
        if self.form_fournisseur_frame.winfo_viewable():
            self.form_fournisseur_frame.pack_forget()
        else:
            self.form_fournisseur_frame.pack(pady=10, fill=tk.X, padx=10)

    def toggle_modif_fournisseur(self):
        if self.modif_fournisseur_frame.winfo_viewable():
            self.modif_fournisseur_frame.pack_forget()
        else:
            if not self.entry_id_fournisseur_modif.get():
                messagebox.showerror("Erreur", "Veuillez sélectionner un fournisseur dans la liste.")
                return
            self.modif_fournisseur_frame.pack(pady=10, fill=tk.X, padx=10)

    def remplir_tableau_fournisseurs(self):
        for row in getattr(self, 'tree_fournisseurs', []).get_children():
            self.tree_fournisseurs.delete(row)
        fournisseurs = self.fournisseur_controller.afficher_tous()
        for four in fournisseurs:
            self.tree_fournisseurs.insert("", tk.END, values=(four.id_fournisseur, four.nom_fournisseur))

    def ajouter_fournisseur(self):
        nom = self.entry_nom_fournisseur.get().strip()
        if not nom:
            messagebox.showerror("Erreur", "Le nom est obligatoire.")
            return
        succes, message = self.fournisseur_controller.ajouter_fournisseur(nom)
        if succes:
            messagebox.showinfo("Succès", message)
            self.entry_nom_fournisseur.delete(0, tk.END)
            self.remplir_tableau_fournisseurs()
        else:
            messagebox.showerror("Erreur", message)

    def selection_fournisseur(self, event):
        selected = self.tree_fournisseurs.selection()
        if not selected:
            return
        values = self.tree_fournisseurs.item(selected[0], 'values')
        self.entry_id_fournisseur_modif.config(state='normal')
        self.entry_id_fournisseur_modif.delete(0, tk.END)
        self.entry_id_fournisseur_modif.insert(0, values[0])
        self.entry_id_fournisseur_modif.config(state='readonly')
        self.entry_nom_fournisseur_modif.delete(0, tk.END)
        self.entry_nom_fournisseur_modif.insert(0, values[1])

    def modifier_fournisseur(self):
        id_fournisseur = self.entry_id_fournisseur_modif.get()
        nom = self.entry_nom_fournisseur_modif.get().strip()
        if not id_fournisseur:
            messagebox.showerror("Erreur", "Aucun fournisseur sélectionné.")
            return
        if not nom:
            messagebox.showerror("Erreur", "Le nom est obligatoire.")
            return
        try:
            id_fournisseur = int(id_fournisseur)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        succes, message = self.fournisseur_controller.modifier_fournisseur(id_fournisseur, nom)
        if succes:
            messagebox.showinfo("Succès", message)
            self.remplir_tableau_fournisseurs()
        else:
            messagebox.showerror("Erreur", message)

    def supprimer_fournisseur(self):
        id_fournisseur = self.entry_id_fournisseur_modif.get()
        if not id_fournisseur:
            messagebox.showerror("Erreur", "Aucun fournisseur sélectionné.")
            return
        try:
            id_fournisseur = int(id_fournisseur)
        except ValueError:
            messagebox.showerror("Erreur", "ID invalide.")
            return
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer le fournisseur {id_fournisseur} ?"):
            succes, message = self.fournisseur_controller.supprimer_fournisseur(id_fournisseur)
            if succes:
                messagebox.showinfo("Succès", message)
                self.remplir_tableau_fournisseurs()
                self.entry_id_fournisseur_modif.config(state='normal')
                self.entry_id_fournisseur_modif.delete(0, tk.END)
                self.entry_id_fournisseur_modif.config(state='readonly')
                self.entry_nom_fournisseur_modif.delete(0, tk.END)
            else:
                messagebox.showerror("Erreur", message)

    def show_stats(self):
        self.clear_content()
        
        # Titre
        ttk.Label(self.content_frame, text="Statistiques", font=("Arial", 16, "bold")).pack(pady=15)
        
        # Conteneur pour les statistiques en grille
        stats_frame = ttk.Frame(self.content_frame)
        stats_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Récupérer les données
        nb_clients = self.client_controller.obtenir_nombre_clients()
        nb_commandes = self.commande_controller.obtenir_nombre_commandes()
        produits = self.produit_controller.afficher_tous()
        nb_produits = len(produits)
        produits_stock_faible = self.produit_controller.afficher_stock_faible(10)
        nb_livreurs = len(self.livreur_controller.afficher_tous())
        nb_fournisseurs = len(self.fournisseur_controller.afficher_tous())
        
        # Calcul du stock total et valeur totale
        stock_total = sum(p.stock_produit for p in produits)
        valeur_totale = sum(p.prix_produit * p.stock_produit for p in produits)
        
        # ===== BLOC 1: Statistiques Générales =====
        general_frame = ttk.LabelFrame(stats_frame, text="Statistiques Générales", padding=15)
        general_frame.pack(fill=tk.BOTH, expand=False, pady=10)
        
        # Grille 2x3 pour les statistiques principales
        stat_cards_frame = ttk.Frame(general_frame)
        stat_cards_frame.pack(fill=tk.BOTH, expand=True)
        
        # Carte 1: Clients
        self._create_stat_card(stat_cards_frame, "Clients", str(nb_clients), "👥", 0, 0)
        
        # Carte 2: Commandes
        self._create_stat_card(stat_cards_frame, "Commandes", str(nb_commandes), "📦", 0, 1)
        
        # Carte 3: Produits
        self._create_stat_card(stat_cards_frame, "Produits", str(nb_produits), "🏷️", 0, 2)
        
        # Carte 4: Livreurs
        self._create_stat_card(stat_cards_frame, "Livreurs", str(nb_livreurs), "🚚", 1, 0)
        
        # Carte 5: Fournisseurs
        self._create_stat_card(stat_cards_frame, "Fournisseurs", str(nb_fournisseurs), "🏭", 1, 1)
        
        # Carte 6: Stock Total
        self._create_stat_card(stat_cards_frame, "Stock Total", str(stock_total), "📊", 1, 2)
        
        # ===== BLOC 2: Informations Stock =====
        stock_frame = ttk.LabelFrame(stats_frame, text="Informations Stock", padding=15)
        stock_frame.pack(fill=tk.BOTH, expand=False, pady=10)
        
        stock_info_frame = ttk.Frame(stock_frame)
        stock_info_frame.pack(fill=tk.BOTH)
        
        ttk.Label(stock_info_frame, text="Valeur totale du stock:", font=("Arial", 11, "bold")).pack(anchor='w', pady=5)
        ttk.Label(stock_info_frame, text=f"${valeur_totale:,.2f}", font=("Arial", 13), foreground="green").pack(anchor='w', padx=20)
        
        ttk.Label(stock_info_frame, text=f"Produits en rupture (<10 unités):", font=("Arial", 11, "bold")).pack(anchor='w', pady=(15, 5))
        
        if produits_stock_faible:
            # Créer un tableau pour les produits en rupture
            rupture_frame = ttk.Frame(stock_info_frame)
            rupture_frame.pack(fill=tk.BOTH, padx=20, pady=10)
            
            # En-têtes
            ttk.Label(rupture_frame, text="Produit", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky='w', padx=5)
            ttk.Label(rupture_frame, text="Stock", font=("Arial", 10, "bold")).grid(row=0, column=1, sticky='w', padx=5)
            ttk.Label(rupture_frame, text="Prix", font=("Arial", 10, "bold")).grid(row=0, column=2, sticky='w', padx=5)
            
            # Ligne de séparation
            ttk.Separator(rupture_frame, orient='horizontal').grid(row=1, column=0, columnspan=3, sticky='ew', pady=5)
            
            # Données
            for idx, prod in enumerate(produits_stock_faible, start=2):
                ttk.Label(rupture_frame, text=prod.nom_produit).grid(row=idx, column=0, sticky='w', padx=5, pady=3)
                ttk.Label(rupture_frame, text=str(prod.stock_produit), foreground="red", font=("Arial", 9, "bold")).grid(row=idx, column=1, sticky='w', padx=5, pady=3)
                ttk.Label(rupture_frame, text=f"${prod.prix_produit:.2f}").grid(row=idx, column=2, sticky='w', padx=5, pady=3)
        else:
            ttk.Label(stock_info_frame, text="✓ Tous les produits sont en stock suffisant", font=("Arial", 10), foreground="green").pack(anchor='w', padx=20)
        
        # ===== BLOC 3: Actions =====
        action_frame = ttk.Frame(stats_frame)
        action_frame.pack(fill=tk.X, pady=20)
        
        ttk.Button(action_frame, text="Rafraîchir", command=self.show_stats).pack(side=tk.LEFT, padx=5)
        ttk.Button(action_frame, text="Exporter Rapport", command=self.exporter_statistiques).pack(side=tk.LEFT, padx=5)
    
    def _create_stat_card(self, parent, label, value, emoji, row, col):
        """Crée une carte de statistique"""
        card = ttk.Frame(parent, relief='solid', borderwidth=1)
        card.grid(row=row, column=col, sticky='nsew', padx=10, pady=10)
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
        
        # Contenu de la carte
        ttk.Label(card, text=emoji, font=("Arial", 24)).pack(pady=(10, 0))
        ttk.Label(card, text=value, font=("Arial", 20, "bold")).pack(pady=5)
        ttk.Label(card, text=label, font=("Arial", 11)).pack(pady=(0, 10))
    
    def exporter_statistiques(self):
        """Exporte un rapport de statistiques en texte"""
        try:
            # Récupérer les données
            nb_clients = self.client_controller.obtenir_nombre_clients()
            nb_commandes = self.commande_controller.obtenir_nombre_commandes()
            produits = self.produit_controller.afficher_tous()
            nb_produits = len(produits)
            produits_stock_faible = self.produit_controller.afficher_stock_faible(10)
            nb_livreurs = len(self.livreur_controller.afficher_tous())
            nb_fournisseurs = len(self.fournisseur_controller.afficher_tous())
            stock_total = sum(p.stock_produit for p in produits)
            valeur_totale = sum(p.prix_produit * p.stock_produit for p in produits)
            
            # Créer le rapport
            from datetime import datetime
            rapport = []
            rapport.append("=" * 60)
            rapport.append("RAPPORT DE STATISTIQUES - GESTION DE VENTES")
            rapport.append(f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
            rapport.append("=" * 60)
            
            rapport.append("\n📊 STATISTIQUES GÉNÉRALES")
            rapport.append("-" * 60)
            rapport.append(f"Nombre de clients: {nb_clients}")
            rapport.append(f"Nombre de commandes: {nb_commandes}")
            rapport.append(f"Nombre de produits: {nb_produits}")
            rapport.append(f"Nombre de livreurs: {nb_livreurs}")
            rapport.append(f"Nombre de fournisseurs: {nb_fournisseurs}")
            
            rapport.append("\n📦 INFORMATIONS STOCK")
            rapport.append("-" * 60)
            rapport.append(f"Stock total: {stock_total} unités")
            rapport.append(f"Valeur totale du stock: ${valeur_totale:,.2f}")
            
            rapport.append("\n⚠️  PRODUITS EN RUPTURE (<10 unités)")
            rapport.append("-" * 60)
            if produits_stock_faible:
                for prod in produits_stock_faible:
                    rapport.append(f"  • {prod.nom_produit}: {prod.stock_produit} unité(s) - ${prod.prix_produit:.2f}")
            else:
                rapport.append("  ✓ Aucun produit en rupture")
            
            rapport.append("\n" + "=" * 60)
            
            # Sauvegarder le rapport
            from tkinter import filedialog
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Fichiers texte", "*.txt"), ("Tous les fichiers", "*.*")],
                initialfile=f"rapport_stats_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("\n".join(rapport))
                messagebox.showinfo("Succès", f"Rapport exporté avec succès:\n{filename}")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationVenteTk(root)
    root.mainloop()
