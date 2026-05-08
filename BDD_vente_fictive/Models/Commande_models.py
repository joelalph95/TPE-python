from .Connexion_base import Connexion_base
from datetime import date

class Commande:
    """Modèle pour les commandes"""
    
    def __init__(self, id_commande=None, id_client=None, date_commande=None, 
                 est_livre=False, id_livreur=None):
        self.id_commande = id_commande
        self.id_client = id_client
        self.date_commande = date_commande if date_commande else date.today()
        self.est_livre = est_livre
        self.id_livreur = id_livreur
    
    def __str__(self):
        statut = "Livrée" if self.est_livre else "En cours"
        return f"ID: {self.id_commande} | Client: {self.id_client} | Date: {self.date_commande} | Statut: {statut}"


class CommandeModel:
    """Modèle de données pour les commandes"""
    
    def __init__(self, connexion_bdd):
        self.bdd = connexion_bdd
    
    def ajouter(self, commande):
        """Ajoute une commande à la base de données"""
        requete = """INSERT INTO commandes (id_client, date_commande, est_livre, id_livreur)
                     VALUES (%s, %s, %s, %s)"""
        parametres = (commande.id_client, commande.date_commande, 
                     commande.est_livre, commande.id_livreur)
        
        if self.bdd.executer_modification(requete, parametres):
            commande.id_commande = self.bdd.obtenir_dernier_id_insere()
            return True
        return False
    
    def obtenir_tous(self):
        """Récupère toutes les commandes"""
        requete = "SELECT * FROM commandes"
        resultats = self.bdd.executer_requete(requete)
        
        commandes = []
        if resultats:
            for ligne in resultats:
                commande = Commande(ligne[0], ligne[1], ligne[2], bool(ligne[3]), ligne[4])
                commandes.append(commande)
        
        return commandes
    
    def obtenir_par_id(self, id_commande):
        """Récupère une commande par son ID"""
        requete = "SELECT * FROM commandes WHERE id_commande = %s"
        resultats = self.bdd.executer_requete(requete, (id_commande,))
        
        if resultats and len(resultats) > 0:
            ligne = resultats[0]
            return Commande(ligne[0], ligne[1], ligne[2], bool(ligne[3]), ligne[4])
        
        return None
    
    def obtenir_par_client(self, id_client):
        """Récupère les commandes d'un client"""
        requete = "SELECT * FROM commandes WHERE id_client = %s ORDER BY date_commande DESC"
        resultats = self.bdd.executer_requete(requete, (id_client,))
        
        commandes = []
        if resultats:
            for ligne in resultats:
                commande = Commande(ligne[0], ligne[1], ligne[2], bool(ligne[3]), ligne[4])
                commandes.append(commande)
        
        return commandes
    
    def obtenir_non_livrees(self):
        """Récupère toutes les commandes non livrées"""
        requete = "SELECT * FROM commandes WHERE est_livre = 0 ORDER BY date_commande ASC"
        resultats = self.bdd.executer_requete(requete)
        
        commandes = []
        if resultats:
            for ligne in resultats:
                commande = Commande(ligne[0], ligne[1], ligne[2], bool(ligne[3]), ligne[4])
                commandes.append(commande)
        
        return commandes
    
    def marquer_livree(self, id_commande, id_livreur=None):
        """Marque une commande comme livrée"""
        requete = "UPDATE commandes SET est_livre=1, id_livreur=%s WHERE id_commande=%s"
        parametres = (id_livreur, id_commande)
        
        return self.bdd.executer_modification(requete, parametres)
    
    def modifier(self, commande):
        """Modifie une commande"""
        requete = """UPDATE commandes 
                     SET id_client=%s, date_commande=%s, est_livre=%s, id_livreur=%s
                     WHERE id_commande=%s"""
        parametres = (commande.id_client, commande.date_commande, 
                     commande.est_livre, commande.id_livreur, commande.id_commande)
        
        return self.bdd.executer_modification(requete, parametres)
    
    def supprimer(self, id_commande):
        """Supprime une commande"""
        requete = "DELETE FROM commandes WHERE id_commande = %s"
        return self.bdd.executer_modification(requete, (id_commande,))
    
    def obtenir_nombre_commandes(self):
        """Retourne le nombre total de commandes"""
        requete = "SELECT COUNT(*) FROM commandes"
        resultats = self.bdd.executer_requete(requete)
        
        if resultats:
            return resultats[0][0]
        return 0
