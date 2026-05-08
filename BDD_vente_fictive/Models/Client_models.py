from .Connexion_base import Connexion_base

class Client:
    """Modèle pour les clients"""
    
    def __init__(self, id_client=None, nom_client='', email_client='', adresse_client=''):
        self.id_client = id_client
        self.nom_client = nom_client
        self.email_client = email_client
        self.adresse_client = adresse_client
    
    def __str__(self):
        return f"ID: {self.id_client} | {self.nom_client} | {self.email_client} | {self.adresse_client}"


class ClientModel:
    """Modèle de données pour les clients"""
    
    def __init__(self, connexion_bdd):
        self.bdd = connexion_bdd
    
    def ajouter(self, client):
        """Ajoute un client à la base de données"""
        requete = """INSERT INTO clients (nom_client, email_client, adresse_client)
                     VALUES (%s, %s, %s)"""
        parametres = (client.nom_client, client.email_client, client.adresse_client)
        
        if self.bdd.executer_modification(requete, parametres):
            client.id_client = self.bdd.obtenir_dernier_id_insere()
            return True
        return False
    
    def obtenir_tous(self):
        """Récupère tous les clients"""
        requete = "SELECT * FROM clients"
        resultats = self.bdd.executer_requete(requete)
        
        clients = []
        if resultats:
            for ligne in resultats:
                client = Client(ligne[0], ligne[1], ligne[2], ligne[3])
                clients.append(client)
        
        return clients
    
    def obtenir_par_id(self, id_client):
        """Récupère un client par son ID"""
        requete = "SELECT * FROM clients WHERE id_client = %s"
        resultats = self.bdd.executer_requete(requete, (id_client,))
        
        if resultats and len(resultats) > 0:
            ligne = resultats[0]
            return Client(ligne[0], ligne[1], ligne[2], ligne[3])
        
        return None
    
    def obtenir_par_email(self, email):
        """Récupère un client par son email"""
        requete = "SELECT * FROM clients WHERE email_client = %s"
        resultats = self.bdd.executer_requete(requete, (email,))
        
        if resultats and len(resultats) > 0:
            ligne = resultats[0]
            return Client(ligne[0], ligne[1], ligne[2], ligne[3])
        
        return None
    
    def modifier(self, client):
        """Modifie un client"""
        requete = """UPDATE clients 
                     SET nom_client=%s, email_client=%s, adresse_client=%s
                     WHERE id_client=%s"""
        parametres = (client.nom_client, client.email_client, 
                     client.adresse_client, client.id_client)
        
        return self.bdd.executer_modification(requete, parametres)
    
    def supprimer(self, id_client):
        """Supprime un client"""
        requete = "DELETE FROM clients WHERE id_client = %s"
        return self.bdd.executer_modification(requete, (id_client,))
    
    def obtenir_nombre_clients(self):
        """Retourne le nombre total de clients"""
        requete = "SELECT COUNT(*) FROM clients"
        resultats = self.bdd.executer_requete(requete)
        
        if resultats:
            return resultats[0][0]
        return 0
