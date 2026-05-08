from Models.Client_models import ClientModel, Client

class ClientController:
    """Contrôleur pour la gestion des clients"""
    
    def __init__(self, model_client):
        self.model = model_client
    
    def ajouter_client(self, nom, email, adresse):
        """Ajoute un client"""
        # Vérifier que l'email n'existe pas déjà
        if self.model.obtenir_par_email(email):
            return False, f"Un client avec l'email '{email}' existe déjà"
        
        client = Client(nom_client=nom, email_client=email, adresse_client=adresse)
        
        if self.model.ajouter(client):
            return True, f"Client '{nom}' ajouté avec succès (ID: {client.id_client})"
        return False, "Erreur lors de l'ajout du client"
    
    def afficher_tous(self):
        """Affiche tous les clients"""
        clients = self.model.obtenir_tous()
        return clients
    
    def afficher_par_id(self, id_client):
        """Affiche un client"""
        client = self.model.obtenir_par_id(id_client)
        return client
    
    def afficher_par_email(self, email):
        """Affiche un client par email"""
        client = self.model.obtenir_par_email(email)
        return client
    
    def modifier_client(self, id_client, nom=None, email=None, adresse=None):
        """Modifie un client"""
        client = self.model.obtenir_par_id(id_client)
        
        if not client:
            return False, "Client introuvable"
        
        if nom:
            client.nom_client = nom
        if email:
            # Vérifier que le nouvel email n'existe pas déjà
            client_email = self.model.obtenir_par_email(email)
            if client_email and client_email.id_client != id_client:
                return False, f"Un autre client avec l'email '{email}' existe déjà"
            client.email_client = email
        if adresse:
            client.adresse_client = adresse
        
        if self.model.modifier(client):
            return True, f"Client {id_client} modifié avec succès"
        return False, "Erreur lors de la modification"
    
    def supprimer_client(self, id_client):
        """Supprime un client"""
        if self.model.supprimer(id_client):
            return True, f"Client {id_client} supprimé avec succès"
        return False, "Erreur lors de la suppression"
    
    def obtenir_nombre_clients(self):
        """Obtient le nombre total de clients"""
        return self.model.obtenir_nombre_clients()
