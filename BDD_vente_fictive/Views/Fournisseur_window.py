class FournisseurView:
    """Vue pour la gestion des fournisseurs"""
    
    @staticmethod
    def afficher_menu():
        """Affiche le menu des fournisseurs"""
        print("\n" + "="*50)
        print("       GESTION DES FOURNISSEURS")
        print("="*50)
        print("1. Ajouter un fournisseur")
        print("2. Afficher tous les fournisseurs")
        print("3. Afficher un fournisseur par ID")
        print("4. Modifier un fournisseur")
        print("5. Supprimer un fournisseur")
        print("6. Afficher le nombre de produits d'un fournisseur")
        print("0. Retour au menu principal")
        print("="*50)
    
    @staticmethod
    def afficher_fournisseurs(fournisseurs):
        """Affiche la liste des fournisseurs"""
        if not fournisseurs:
            print("\n❌ Aucun fournisseur trouvé.")
            return
        
        print("\n" + "-"*50)
        print(f"{'ID':<8} {'Nom':<40}")
        print("-"*50)
        
        for fournisseur in fournisseurs:
            print(f"{fournisseur.id_fournisseur:<8} {fournisseur.nom_fournisseur:<40}")
        
        print("-"*50)
    
    @staticmethod
    def afficher_fournisseur_detail(fournisseur):
        """Affiche les détails d'un fournisseur"""
        if not fournisseur:
            print("\n❌ Fournisseur introuvable.")
            return
        
        print("\n" + "="*40)
        print("       DÉTAILS DU FOURNISSEUR")
        print("="*40)
        print(f"ID: {fournisseur.id_fournisseur}")
        print(f"Nom: {fournisseur.nom_fournisseur}")
        print("="*40)
    
    @staticmethod
    def saisir_nouveau_fournisseur():
        """Saisit les données pour créer un nouveau fournisseur"""
        print("\n--- AJOUTER UN FOURNISSEUR ---")
        nom = input("Nom du fournisseur: ").strip()
        
        if not nom:
            print("❌ Erreur: Le nom est obligatoire")
            return None
        
        return nom
    
    @staticmethod
    def saisir_modification_fournisseur():
        """Saisit les données pour modifier un fournisseur"""
        print("\n--- MODIFIER UN FOURNISSEUR ---")
        try:
            id_fournisseur = int(input("ID du fournisseur à modifier: "))
        except ValueError:
            print("❌ Erreur: ID invalide")
            return None
        
        nom = input("Nouveau nom (optionnel): ").strip()
        
        return id_fournisseur, nom
    
    @staticmethod
    def afficher_message(succès, message):
        """Affiche un message"""
        if succès:
            print(f"\n✓ {message}")
        else:
            print(f"\n❌ {message}")
