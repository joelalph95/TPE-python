class CommandeView:
    """Vue pour la gestion des commandes"""
    
    @staticmethod
    def afficher_menu():
        """Affiche le menu des commandes"""
        print("\n" + "="*50)
        print("       GESTION DES COMMANDES")
        print("="*50)
        print("1. Créer une nouvelle commande")
        print("2. Afficher toutes les commandes")
        print("3. Afficher une commande par ID")
        print("4. Afficher les commandes d'un client")
        print("5. Afficher les commandes non livrées")
        print("6. Marquer une commande comme livrée")
        print("7. Modifier une commande")
        print("8. Supprimer une commande")
        print("9. Nombre total de commandes")
        print("0. Retour au menu principal")
        print("="*50)
    
    @staticmethod
    def afficher_commandes(commandes):
        """Affiche la liste des commandes"""
        if not commandes:
            print("\n❌ Aucune commande trouvée.")
            return
        
        print("\n" + "-"*100)
        print(f"{'ID':<8} {'Client':<10} {'Date':<12} {'Statut':<12} {'Livreur':<10}")
        print("-"*100)
        
        for commande in commandes:
            statut = "Livrée" if commande.est_livre else "En cours"
            livreur = str(commande.id_livreur) if commande.id_livreur else "-"
            print(f"{commande.id_commande:<8} {commande.id_client:<10} "
                  f"{str(commande.date_commande):<12} {statut:<12} {livreur:<10}")
        
        print("-"*100)
    
    @staticmethod
    def afficher_commande_detail(commande):
        """Affiche les détails d'une commande"""
        if not commande:
            print("\n❌ Commande introuvable.")
            return
        
        statut = "Livrée" if commande.est_livre else "En cours"
        
        print("\n" + "="*50)
        print("       DÉTAILS DE LA COMMANDE")
        print("="*50)
        print(f"ID: {commande.id_commande}")
        print(f"Client ID: {commande.id_client}")
        print(f"Date: {commande.date_commande}")
        print(f"Statut: {statut}")
        print(f"Livreur ID: {commande.id_livreur if commande.id_livreur else '-'}")
        print("="*50)
    
    @staticmethod
    def saisir_nouvelle_commande():
        """Saisit les données pour créer une nouvelle commande"""
        print("\n--- CRÉER UNE COMMANDE ---")
        try:
            id_client = int(input("ID du client: "))
            id_livreur_str = input("ID du livreur (optionnel): ").strip()
            id_livreur = int(id_livreur_str) if id_livreur_str else None
        except ValueError:
            print("❌ Erreur: Veuillez entrer des valeurs numériques correctes")
            return None
        
        return id_client, id_livreur
    
    @staticmethod
    def saisir_modification_commande():
        """Saisit les données pour modifier une commande"""
        print("\n--- MODIFIER UNE COMMANDE ---")
        try:
            id_commande = int(input("ID de la commande à modifier: "))
        except ValueError:
            print("❌ Erreur: ID invalide")
            return None
        
        print("(Laissez vide pour ne pas modifier)")
        id_client_str = input("Nouvel ID client (optionnel): ").strip()
        id_livreur_str = input("Nouvel ID livreur (optionnel): ").strip()
        est_livre_str = input("Livrée (oui/non) (optionnel): ").strip().lower()
        
        id_client = int(id_client_str) if id_client_str else None
        id_livreur = int(id_livreur_str) if id_livreur_str else None
        est_livre = True if est_livre_str == "oui" else (False if est_livre_str == "non" else None)
        
        return id_commande, id_client, id_livreur, est_livre
    
    @staticmethod
    def saisir_id_commande_livree():
        """Saisit l'ID d'une commande à marquer comme livrée"""
        print("\n--- MARQUER COMME LIVRÉE ---")
        try:
            id_commande = int(input("ID de la commande: "))
            id_livreur_str = input("ID du livreur (optionnel): ").strip()
            id_livreur = int(id_livreur_str) if id_livreur_str else None
        except ValueError:
            print("❌ Erreur: Veuillez entrer des valeurs numériques correctes")
            return None
        
        return id_commande, id_livreur
    
    @staticmethod
    def afficher_message(succès, message):
        """Affiche un message"""
        if succès:
            print(f"\n✓ {message}")
        else:
            print(f"\n❌ {message}")
