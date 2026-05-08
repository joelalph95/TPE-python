class ClientView:
    """Vue pour la gestion des clients"""
    
    @staticmethod
    def afficher_menu():
        """Affiche le menu des clients"""
        print("\n" + "="*50)
        print("       GESTION DES CLIENTS")
        print("="*50)
        print("1. Ajouter un client")
        print("2. Afficher tous les clients")
        print("3. Afficher un client par ID")
        print("4. Afficher un client par email")
        print("5. Modifier un client")
        print("6. Supprimer un client")
        print("7. Nombre total de clients")
        print("0. Retour au menu principal")
        print("="*50)
    
    @staticmethod
    def afficher_clients(clients):
        """Affiche la liste des clients"""
        if not clients:
            print("\n❌ Aucun client trouvé.")
            return
        
        print("\n" + "-"*100)
        print(f"{'ID':<8} {'Nom':<20} {'Email':<30} {'Adresse':<40}")
        print("-"*100)
        
        for client in clients:
            print(f"{client.id_client:<8} {client.nom_client:<20} {client.email_client:<30} {client.adresse_client:<40}")
        
        print("-"*100)
    
    @staticmethod
    def afficher_client_detail(client):
        """Affiche les détails d'un client"""
        if not client:
            print("\n❌ Client introuvable.")
            return
        
        print("\n" + "="*50)
        print("       DÉTAILS DU CLIENT")
        print("="*50)
        print(f"ID: {client.id_client}")
        print(f"Nom: {client.nom_client}")
        print(f"Email: {client.email_client}")
        print(f"Adresse: {client.adresse_client}")
        print("="*50)
    
    @staticmethod
    def saisir_nouveau_client():
        """Saisit les données pour créer un nouveau client"""
        print("\n--- AJOUTER UN CLIENT ---")
        nom = input("Nom du client: ").strip()
        email = input("Email du client: ").strip()
        adresse = input("Adresse du client: ").strip()
        
        if not nom or not email or not adresse:
            print("❌ Erreur: Tous les champs sont obligatoires")
            return None
        
        return nom, email, adresse
    
    @staticmethod
    def saisir_modification_client():
        """Saisit les données pour modifier un client"""
        print("\n--- MODIFIER UN CLIENT ---")
        try:
            id_client = int(input("ID du client à modifier: "))
        except ValueError:
            print("❌ Erreur: ID invalide")
            return None
        
        print("(Laissez vide pour ne pas modifier)")
        nom = input("Nouveau nom (optionnel): ").strip()
        email = input("Nouvel email (optionnel): ").strip()
        adresse = input("Nouvelle adresse (optionnel): ").strip()
        
        return id_client, nom, email, adresse
    
    @staticmethod
    def saisir_email():
        """Saisit une adresse email"""
        email = input("Email du client: ").strip()
        return email if email else None
    
    @staticmethod
    def afficher_message(succès, message):
        """Affiche un message"""
        if succès:
            print(f"\n✓ {message}")
        else:
            print(f"\n❌ {message}")
