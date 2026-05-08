class ProduitView:
    """Vue pour la gestion des produits"""
    
    @staticmethod
    def afficher_menu():
        """Affiche le menu des produits"""
        print("\n" + "="*50)
        print("       GESTION DES PRODUITS")
        print("="*50)
        print("1. Ajouter un produit")
        print("2. Afficher tous les produits")
        print("3. Afficher un produit par ID")
        print("4. Afficher les produits d'un fournisseur")
        print("5. Modifier un produit")
        print("6. Supprimer un produit")
        print("7. Afficher les produits en rupture de stock")
        print("8. Réduire le stock d'un produit")
        print("0. Retour au menu principal")
        print("="*50)
    
    @staticmethod
    def afficher_produits(produits):
        """Affiche la liste des produits"""
        if not produits:
            print("\n❌ Aucun produit trouvé.")
            return
        
        print("\n" + "-"*90)
        print(f"{'ID':<6} {'Nom':<25} {'Prix':<12} {'Stock':<10} {'Fournisseur':<10}")
        print("-"*90)
        
        for produit in produits:
            print(f"{produit.id_produit:<6} {produit.nom_produit:<25} "
                  f"{produit.prix_produit:<12} {produit.stock_produit:<10} {produit.id_fournisseur:<10}")
        
        print("-"*90)
    
    @staticmethod
    def afficher_produit_detail(produit):
        """Affiche les détails d'un produit"""
        if not produit:
            print("\n❌ Produit introuvable.")
            return
        
        print("\n" + "="*40)
        print("       DÉTAILS DU PRODUIT")
        print("="*40)
        print(f"ID: {produit.id_produit}")
        print(f"Nom: {produit.nom_produit}")
        print(f"Prix: {produit.prix_produit} Ar")
        print(f"Stock: {produit.stock_produit} unité(s)")
        print(f"Fournisseur ID: {produit.id_fournisseur}")
        print("="*40)
    
    @staticmethod
    def saisir_nouveau_produit():
        """Saisit les données pour créer un nouveau produit"""
        print("\n--- AJOUTER UN PRODUIT ---")
        nom = input("Nom du produit: ").strip()
        
        try:
            prix = int(input("Prix du produit: "))
            stock = int(input("Stock initial: "))
            id_fournisseur = int(input("ID du fournisseur: "))
        except ValueError:
            print("❌ Erreur: Veuillez entrer des valeurs numériques correctes")
            return None
        
        return nom, prix, stock, id_fournisseur
    
    @staticmethod
    def saisir_modification_produit():
        """Saisit les données pour modifier un produit"""
        print("\n--- MODIFIER UN PRODUIT ---")
        try:
            id_produit = int(input("ID du produit à modifier: "))
        except ValueError:
            print("❌ Erreur: ID invalide")
            return None
        
        print("(Laissez vide pour ne pas modifier)")
        nom = input("Nouveau nom (optionnel): ").strip()
        prix_str = input("Nouveau prix (optionnel): ").strip()
        stock_str = input("Nouveau stock (optionnel): ").strip()
        id_fournisseur_str = input("Nouvel ID fournisseur (optionnel): ").strip()
        
        prix = int(prix_str) if prix_str else None
        stock = int(stock_str) if stock_str else None
        id_fournisseur = int(id_fournisseur_str) if id_fournisseur_str else None
        
        return id_produit, nom, prix, stock, id_fournisseur
    
    @staticmethod
    def afficher_message(succès, message):
        """Affiche un message"""
        if succès:
            print(f"\n✓ {message}")
        else:
            print(f"\n❌ {message}")
