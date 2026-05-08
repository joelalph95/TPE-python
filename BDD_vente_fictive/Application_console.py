import sys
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

from Views.Produit_window import ProduitView
from Views.Client_window import ClientView
from Views.Commande_window import CommandeView
from Views.Livreur_window import LivreurView
from Views.Fournisseur_window import FournisseurView


class ApplicationVente:
    
    def __init__(self):
        """Initialise l'application"""
        self.bdd = None
        self.produit_controller = None
        self.client_controller = None
        self.commande_controller = None
        self.livreur_controller = None
        self.fournisseur_controller = None
        
        self.initialiser()
    
    def initialiser(self):
        """Initialise la connexion et les contrôleurs"""
        print("\n" + "="*50)
        print("   INITIALISATION DE L'APPLICATION")
        print("="*50)
        
        # Connexion à la base de données
        self.bdd = Connexion_base(
            host='localhost',
            user='root',
            password='',
            database='donnees_vente_fictives'
        )
        
        if not self.bdd.connecter():
            print(" Impossible de se connecter à la base de données")
            sys.exit(1)
        
        # Initialisation des models
        produit_model = ProduitModel(self.bdd)
        client_model = ClientModel(self.bdd)
        commande_model = CommandeModel(self.bdd)
        livreur_model = LivreurModel(self.bdd)
        fournisseur_model = FournisseurModel(self.bdd)
        
        # Initialisation des contrôleurs
        self.produit_controller = ProduitController(produit_model)
        self.client_controller = ClientController(client_model)
        self.commande_controller = CommandeController(commande_model)
        self.livreur_controller = LivreurController(livreur_model)
        self.fournisseur_controller = FournisseurController(fournisseur_model)
        
        print("✓ Application initialisée avec succès")
    
    def afficher_menu_principal(self):
        """Affiche le menu principal"""
        print("\n" + "="*50)
        print("       APPLICATION DE GESTION DES VENTES")
        print("="*50)
        print("1. Gestion des produits")
        print("2. Gestion des clients")
        print("3. Gestion des commandes")
        print("4. Gestion des livreurs")
        print("5. Gestion des fournisseurs")
        print("6. Statistiques")
        print("0. Quitter")
        print("="*50)
    
    def afficher_statistiques(self):
        """Affiche les statistiques de l'application"""
        print("\n" + "="*50)
        print("       STATISTIQUES")
        print("="*50)
        
        nb_clients = self.client_controller.obtenir_nombre_clients()
        nb_commandes = self.commande_controller.obtenir_nombre_commandes()
        produits = self.produit_controller.afficher_tous()
        
        print(f"Nombre de clients: {nb_clients}")
        print(f"Nombre de commandes: {nb_commandes}")
        print(f"Nombre de produits: {len(produits)}")
        
        # Produits en rupture de stock
        rupture = self.produit_controller.afficher_stock_faible(10)
        print(f"\nProduits avec stock faible (<10): {len(rupture)}")
        if rupture:
            for prod in rupture:
                print(f"  - {prod.nom_produit}: {prod.stock_produit} unité(s)")
        
        print("="*50)
    
    # GESTION DES PRODUITS
    def gerer_produits(self):
        """Gère les produits"""
        while True:
            ProduitView.afficher_menu()
            choix = input("Votre choix: ").strip()
            
            if choix == "1":
                # Ajouter un produit
                donnees = ProduitView.saisir_nouveau_produit()
                if donnees:
                    nom, prix, stock, id_fournisseur = donnees
                    succes, message = self.produit_controller.ajouter_produit(nom, prix, stock, id_fournisseur)
                    ProduitView.afficher_message(succes, message)
            
            elif choix == "2":
                # Afficher tous les produits
                produits = self.produit_controller.afficher_tous()
                ProduitView.afficher_produits(produits)
            
            elif choix == "3":
                # Afficher par ID
                try:
                    id_produit = int(input("\nID du produit: "))
                    produit = self.produit_controller.afficher_par_id(id_produit)
                    ProduitView.afficher_produit_detail(produit)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "4":
                # Afficher par fournisseur
                try:
                    id_fournisseur = int(input("\nID du fournisseur: "))
                    produits = self.produit_controller.afficher_par_fournisseur(id_fournisseur)
                    ProduitView.afficher_produits(produits)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "5":
                # Modifier un produit
                donnees = ProduitView.saisir_modification_produit()
                if donnees:
                    id_produit, nom, prix, stock, id_fournisseur = donnees
                    succes, message = self.produit_controller.modifier_produit(
                        id_produit, nom, prix, stock, id_fournisseur
                    )
                    ProduitView.afficher_message(succes, message)
            
            elif choix == "6":
                # Supprimer un produit
                try:
                    id_produit = int(input("\nID du produit à supprimer: "))
                    succes, message = self.produit_controller.supprimer_produit(id_produit)
                    ProduitView.afficher_message(succes, message)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "7":
                # Stock faible
                produits = self.produit_controller.afficher_stock_faible(10)
                print("\n⚠️  PRODUITS EN RUPTURE DE STOCK (<10 unités)")
                ProduitView.afficher_produits(produits)
            
            elif choix == "8":
                # Réduire le stock
                try:
                    id_produit = int(input("\nID du produit: "))
                    quantite = int(input("Quantité à réduire: "))
                    succes, message = self.produit_controller.reduire_stock(id_produit, quantite)
                    ProduitView.afficher_message(succes, message)
                except ValueError:
                    print("❌ Valeurs invalides")
            
            elif choix == "0":
                break
            
            else:
                print("❌ Choix invalide")
    
    # GESTION DES CLIENTS
    def gerer_clients(self):
        """Gère les clients"""
        while True:
            ClientView.afficher_menu()
            choix = input("Votre choix: ").strip()
            
            if choix == "1":
                # Ajouter un client
                donnees = ClientView.saisir_nouveau_client()
                if donnees:
                    nom, email, adresse = donnees
                    succes, message = self.client_controller.ajouter_client(nom, email, adresse)
                    ClientView.afficher_message(succes, message)
            
            elif choix == "2":
                # Afficher tous les clients
                clients = self.client_controller.afficher_tous()
                ClientView.afficher_clients(clients)
            
            elif choix == "3":
                # Afficher par ID
                try:
                    id_client = int(input("\nID du client: "))
                    client = self.client_controller.afficher_par_id(id_client)
                    ClientView.afficher_client_detail(client)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "4":
                # Afficher par email
                email = ClientView.saisir_email()
                if email:
                    client = self.client_controller.afficher_par_email(email)
                    ClientView.afficher_client_detail(client)
            
            elif choix == "5":
                # Modifier un client
                donnees = ClientView.saisir_modification_client()
                if donnees:
                    id_client, nom, email, adresse = donnees
                    succes, message = self.client_controller.modifier_client(
                        id_client, nom, email, adresse
                    )
                    ClientView.afficher_message(succes, message)
            
            elif choix == "6":
                # Supprimer un client
                try:
                    id_client = int(input("\nID du client à supprimer: "))
                    succes, message = self.client_controller.supprimer_client(id_client)
                    ClientView.afficher_message(succes, message)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "7":
                # Nombre total de clients
                nb = self.client_controller.obtenir_nombre_clients()
                print(f"\n✓ Nombre total de clients: {nb}")
            
            elif choix == "0":
                break
            
            else:
                print("❌ Choix invalide")
    
    # GESTION DES COMMANDES
    def gerer_commandes(self):
        """Gère les commandes"""
        while True:
            CommandeView.afficher_menu()
            choix = input("Votre choix: ").strip()
            
            if choix == "1":
                # Créer une commande
                donnees = CommandeView.saisir_nouvelle_commande()
                if donnees:
                    id_client, id_livreur = donnees
                    succes, message, id_commande = self.commande_controller.creer_commande(
                        id_client, id_livreur
                    )
                    CommandeView.afficher_message(succes, message)
            
            elif choix == "2":
                # Afficher toutes les commandes
                commandes = self.commande_controller.afficher_tous()
                CommandeView.afficher_commandes(commandes)
            
            elif choix == "3":
                # Afficher par ID
                try:
                    id_commande = int(input("\nID de la commande: "))
                    commande = self.commande_controller.afficher_par_id(id_commande)
                    CommandeView.afficher_commande_detail(commande)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "4":
                # Afficher par client
                try:
                    id_client = int(input("\nID du client: "))
                    commandes = self.commande_controller.afficher_par_client(id_client)
                    CommandeView.afficher_commandes(commandes)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "5":
                # Afficher non livrées
                commandes = self.commande_controller.afficher_non_livrees()
                print("\n📦 COMMANDES NON LIVRÉES")
                CommandeView.afficher_commandes(commandes)
            
            elif choix == "6":
                # Marquer comme livrée
                donnees = CommandeView.saisir_id_commande_livree()
                if donnees:
                    id_commande, id_livreur = donnees
                    succes, message = self.commande_controller.marquer_livree(id_commande, id_livreur)
                    CommandeView.afficher_message(succes, message)
            
            elif choix == "7":
                # Modifier une commande
                donnees = CommandeView.saisir_modification_commande()
                if donnees:
                    id_commande, id_client, id_livreur, est_livre = donnees
                    succes, message = self.commande_controller.modifier_commande(
                        id_commande, id_client, id_livreur, est_livre
                    )
                    CommandeView.afficher_message(succes, message)
            
            elif choix == "8":
                # Supprimer une commande
                try:
                    id_commande = int(input("\nID de la commande à supprimer: "))
                    succes, message = self.commande_controller.supprimer_commande(id_commande)
                    CommandeView.afficher_message(succes, message)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "9":
                # Nombre total de commandes
                nb = self.commande_controller.obtenir_nombre_commandes()
                print(f"\n✓ Nombre total de commandes: {nb}")
            
            elif choix == "0":
                break
            
            else:
                print("❌ Choix invalide")
    
    # GESTION DES LIVREURS
    def gerer_livreurs(self):
        """Gère les livreurs"""
        while True:
            LivreurView.afficher_menu()
            choix = input("Votre choix: ").strip()
            
            if choix == "1":
                # Ajouter un livreur
                donnees = LivreurView.saisir_nouveau_livreur()
                if donnees:
                    nom, contact = donnees
                    succes, message = self.livreur_controller.ajouter_livreur(nom, contact)
                    LivreurView.afficher_message(succes, message)
            
            elif choix == "2":
                # Afficher tous les livreurs
                livreurs = self.livreur_controller.afficher_tous()
                LivreurView.afficher_livreurs(livreurs)
            
            elif choix == "3":
                # Afficher par ID
                try:
                    id_livreur = int(input("\nID du livreur: "))
                    livreur = self.livreur_controller.afficher_par_id(id_livreur)
                    LivreurView.afficher_livreur_detail(livreur)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "4":
                # Modifier un livreur
                donnees = LivreurView.saisir_modification_livreur()
                if donnees:
                    id_livreur, nom, contact = donnees
                    succes, message = self.livreur_controller.modifier_livreur(
                        id_livreur, nom, contact
                    )
                    LivreurView.afficher_message(succes, message)
            
            elif choix == "5":
                # Supprimer un livreur
                try:
                    id_livreur = int(input("\nID du livreur à supprimer: "))
                    succes, message = self.livreur_controller.supprimer_livreur(id_livreur)
                    LivreurView.afficher_message(succes, message)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "6":
                # Nombre de livraisons
                try:
                    id_livreur = int(input("\nID du livreur: "))
                    nb = self.livreur_controller.obtenir_nombre_livraisons(id_livreur)
                    print(f"\n✓ Nombre de livraisons: {nb}")
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "0":
                break
            
            else:
                print("❌ Choix invalide")
    
    # GESTION DES FOURNISSEURS
    def gerer_fournisseurs(self):
        """Gère les fournisseurs"""
        while True:
            FournisseurView.afficher_menu()
            choix = input("Votre choix: ").strip()
            
            if choix == "1":
                # Ajouter un fournisseur
                nom = FournisseurView.saisir_nouveau_fournisseur()
                if nom:
                    succes, message = self.fournisseur_controller.ajouter_fournisseur(nom)
                    FournisseurView.afficher_message(succes, message)
            
            elif choix == "2":
                # Afficher tous les fournisseurs
                fournisseurs = self.fournisseur_controller.afficher_tous()
                FournisseurView.afficher_fournisseurs(fournisseurs)
            
            elif choix == "3":
                # Afficher par ID
                try:
                    id_fournisseur = int(input("\nID du fournisseur: "))
                    fournisseur = self.fournisseur_controller.afficher_par_id(id_fournisseur)
                    FournisseurView.afficher_fournisseur_detail(fournisseur)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "4":
                # Modifier un fournisseur
                donnees = FournisseurView.saisir_modification_fournisseur()
                if donnees:
                    id_fournisseur, nom = donnees
                    succes, message = self.fournisseur_controller.modifier_fournisseur(
                        id_fournisseur, nom
                    )
                    FournisseurView.afficher_message(succes, message)
            
            elif choix == "5":
                # Supprimer un fournisseur
                try:
                    id_fournisseur = int(input("\nID du fournisseur à supprimer: "))
                    succes, message = self.fournisseur_controller.supprimer_fournisseur(id_fournisseur)
                    FournisseurView.afficher_message(succes, message)
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "6":
                # Nombre de produits
                try:
                    id_fournisseur = int(input("\nID du fournisseur: "))
                    nb = self.fournisseur_controller.obtenir_nombre_produits(id_fournisseur)
                    print(f"\n✓ Nombre de produits: {nb}")
                except ValueError:
                    print("❌ ID invalide")
            
            elif choix == "0":
                break
            
            else:
                print("❌ Choix invalide")
    
    def executer(self):
        """Exécute l'application"""
        while True:
            self.afficher_menu_principal()
            choix = input("Votre choix: ").strip()
            
            if choix == "1":
                self.gerer_produits()
            elif choix == "2":
                self.gerer_clients()
            elif choix == "3":
                self.gerer_commandes()
            elif choix == "4":
                self.gerer_livreurs()
            elif choix == "5":
                self.gerer_fournisseurs()
            elif choix == "6":
                self.afficher_statistiques()
            elif choix == "0":
                print("\n✓ Fermeture de l'application...")
                if self.bdd:
                    self.bdd.deconnecter()
                print("Au revoir!")
                break
            else:
                print("❌ Choix invalide")


if __name__ == "__main__":
    app = ApplicationVente()
    app.executer()
