from .Connexion_base import Connexion_base

class Livreur:
    """Modèle pour les livreurs"""
    
    def __init__(self, id_livreur=None, nom_livreur='', contact_livreur=''):
        self.id_livreur = id_livreur
        self.nom_livreur = nom_livreur
        self.contact_livreur = contact_livreur
    
    def __str__(self):
        return f"ID: {self.id_livreur} | {self.nom_livreur} | {self.contact_livreur}"


class LivreurModel:
    """Modèle de données pour les livreurs"""
    
    def __init__(self, connexion_bdd):
        self.bdd = connexion_bdd
    
    def ajouter(self, livreur):
        """Ajoute un livreur à la base de données"""
        requete = """INSERT INTO livreurs (nom_livreur, contact_livreur)
                     VALUES (%s, %s)"""
        parametres = (livreur.nom_livreur, livreur.contact_livreur)
        
        if self.bdd.executer_modification(requete, parametres):
            livreur.id_livreur = self.bdd.obtenir_dernier_id_insere()
            return True
        return False
    
    def obtenir_tous(self):
        """Récupère tous les livreurs"""
        requete = "SELECT * FROM livreurs"
        resultats = self.bdd.executer_requete(requete)
        
        livreurs = []
        if resultats:
            for ligne in resultats:
                livreur = Livreur(ligne[0], ligne[1], ligne[2])
                livreurs.append(livreur)
        
        return livreurs
    
    def obtenir_par_id(self, id_livreur):
        """Récupère un livreur par son ID"""
        requete = "SELECT * FROM livreurs WHERE id_livreur = %s"
        resultats = self.bdd.executer_requete(requete, (id_livreur,))
        
        if resultats and len(resultats) > 0:
            ligne = resultats[0]
            return Livreur(ligne[0], ligne[1], ligne[2])
        
        return None
    
    def modifier(self, livreur):
        """Modifie un livreur"""
        requete = """UPDATE livreurs 
                     SET nom_livreur=%s, contact_livreur=%s
                     WHERE id_livreur=%s"""
        parametres = (livreur.nom_livreur, livreur.contact_livreur, livreur.id_livreur)
        
        return self.bdd.executer_modification(requete, parametres)
    
    def supprimer(self, id_livreur):
        """Supprime un livreur"""
        requete = "DELETE FROM livreurs WHERE id_livreur = %s"
        return self.bdd.executer_modification(requete, (id_livreur,))
    
    def obtenir_nombre_livraisons(self, id_livreur):
        """Obtient le nombre de livraisons d'un livreur"""
        requete = "SELECT COUNT(*) FROM commandes WHERE id_livreur = %s"
        resultats = self.bdd.executer_requete(requete, (id_livreur,))
        
        if resultats:
            return resultats[0][0]
        return 0
