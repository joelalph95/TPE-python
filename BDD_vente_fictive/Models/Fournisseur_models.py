from .Connexion_base import Connexion_base

class Fournisseur:
    """Modèle pour les fournisseurs"""
    
    def __init__(self, id_fournisseur=None, nom_fournisseur=''):
        self.id_fournisseur = id_fournisseur
        self.nom_fournisseur = nom_fournisseur
    
    def __str__(self):
        return f"ID: {self.id_fournisseur} | {self.nom_fournisseur}"


class FournisseurModel:
    """Modèle de données pour les fournisseurs"""
    
    def __init__(self, connexion_bdd):
        self.bdd = connexion_bdd
    
    def ajouter(self, fournisseur):
        """Ajoute un fournisseur à la base de données"""
        requete = """INSERT INTO fournisseurs (nom_fournisseur)
                     VALUES (%s)"""
        parametres = (fournisseur.nom_fournisseur,)
        
        if self.bdd.executer_modification(requete, parametres):
            fournisseur.id_fournisseur = self.bdd.obtenir_dernier_id_insere()
            return True
        return False
    
    def obtenir_tous(self):
        """Récupère tous les fournisseurs"""
        requete = "SELECT * FROM fournisseurs"
        resultats = self.bdd.executer_requete(requete)
        
        fournisseurs = []
        if resultats:
            for ligne in resultats:
                fournisseur = Fournisseur(ligne[0], ligne[1])
                fournisseurs.append(fournisseur)
        
        return fournisseurs
    
    def obtenir_par_id(self, id_fournisseur):
        """Récupère un fournisseur par son ID"""
        requete = "SELECT * FROM fournisseurs WHERE id_fournisseur = %s"
        resultats = self.bdd.executer_requete(requete, (id_fournisseur,))
        
        if resultats and len(resultats) > 0:
            ligne = resultats[0]
            return Fournisseur(ligne[0], ligne[1])
        
        return None
    
    def modifier(self, fournisseur):
        """Modifie un fournisseur"""
        requete = """UPDATE fournisseurs 
                     SET nom_fournisseur=%s
                     WHERE id_fournisseur=%s"""
        parametres = (fournisseur.nom_fournisseur, fournisseur.id_fournisseur)
        
        return self.bdd.executer_modification(requete, parametres)
    
    def supprimer(self, id_fournisseur):
        """Supprime un fournisseur"""
        requete = "DELETE FROM fournisseurs WHERE id_fournisseur = %s"
        return self.bdd.executer_modification(requete, (id_fournisseur,))
    
    def obtenir_nombre_produits(self, id_fournisseur):
        """Obtient le nombre de produits d'un fournisseur"""
        requete = "SELECT COUNT(*) FROM produits WHERE id_fournisseur = %s"
        resultats = self.bdd.executer_requete(requete, (id_fournisseur,))
        
        if resultats:
            return resultats[0][0]
        return 0
