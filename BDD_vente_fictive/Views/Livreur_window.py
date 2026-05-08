class LivreurView:
    """Vue pour la gestion des livreurs"""
    
    @staticmethod
    def afficher_menu():
        """Affiche le menu des livreurs"""
        print("\n" + "="*50)
        print("       GESTION DES LIVREURS")
        print("="*50)
        print("1. Ajouter un livreur")
        print("2. Afficher tous les livreurs")
        print("3. Afficher un livreur par ID")
        print("4. Modifier un livreur")
        print("5. Supprimer un livreur")
        print("6. Afficher le nombre de livraisons d'un livreur")
        print("0. Retour au menu principal")
        print("="*50)
    
    @staticmethod
    def afficher_livreurs(livreurs):
        """Affiche la liste des livreurs"""
        if not livreurs:
            print("\n❌ Aucun livreur trouvé.")
            return
        
        print("\n" + "-"*70)
        print(f"{'ID':<8} {'Nom':<25} {'Contact':<25}")
        print("-"*70)
        
        for livreur in livreurs:
            print(f"{livreur.id_livreur:<8} {livreur.nom_livreur:<25} {livreur.contact_livreur:<25}")
        
        print("-"*70)
    
    @staticmethod
    def afficher_livreur_detail(livreur):
        """Affiche les détails d'un livreur"""
        if not livreur:
            print("\n❌ Livreur introuvable.")
            return
        
        print("\n" + "="*40)
        print("       DÉTAILS DU LIVREUR")
        print("="*40)
        print(f"ID: {livreur.id_livreur}")
        print(f"Nom: {livreur.nom_livreur}")
        print(f"Contact: {livreur.contact_livreur}")
        print("="*40)
    
    @staticmethod
    def saisir_nouveau_livreur():
        """Saisit les données pour créer un nouveau livreur"""
        print("\n--- AJOUTER UN LIVREUR ---")
        nom = input("Nom du livreur: ").strip()
        contact = input("Contact du livreur: ").strip()
        
        if not nom or not contact:
            print("❌ Erreur: Tous les champs sont obligatoires")
            return None
        
        return nom, contact
    
    @staticmethod
    def saisir_modification_livreur():
        """Saisit les données pour modifier un livreur"""
        print("\n--- MODIFIER UN LIVREUR ---")
        try:
            id_livreur = int(input("ID du livreur à modifier: "))
        except ValueError:
            print("❌ Erreur: ID invalide")
            return None
        
        print("(Laissez vide pour ne pas modifier)")
        nom = input("Nouveau nom (optionnel): ").strip()
        contact = input("Nouveau contact (optionnel): ").strip()
        
        return id_livreur, nom, contact
    
    @staticmethod
    def afficher_message(succès, message):
        """Affiche un message"""
        if succès:
            print(f"\n✓ {message}")
        else:
            print(f"\n❌ {message}")
