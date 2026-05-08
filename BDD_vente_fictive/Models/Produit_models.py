from .Connexion_base import Connexion_base

class Produit:
    """Modèle pour les produits"""
    
    def __init__(self, id_produit=None, nom_produit='', prix_produit=0, 
                 stock_produit=0, id_fournisseur=None):
        self.id_produit = id_produit
        self.nom_produit = nom_produit
        self.prix_produit = prix_produit
        self.stock_produit = stock_produit
        self.id_fournisseur = id_fournisseur
    
    def __str__(self):
        return f"ID: {self.id_produit} | {self.nom_produit} | {self.prix_produit} Ar | Stock: {self.stock_produit}"


class ProduitModel:
    """Modèle de données pour les produits"""
    
    def __init__(self, connexion_bdd):
        self.bdd = connexion_bdd
    
    def ajouter(self, produit):
        """Ajoute un produit à la base de données"""
        requete = """INSERT INTO produits (nom_produit, prix_produit, stock_produit, id_fournisseur)
                     VALUES (%s, %s, %s, %s)"""
        parametres = (produit.nom_produit, produit.prix_produit, 
                     produit.stock_produit, produit.id_fournisseur)
        
        if self.bdd.executer_modification(requete, parametres):
            produit.id_produit = self.bdd.obtenir_dernier_id_insere()
            return True
        return False
    
    def obtenir_tous(self):
        """Récupère tous les produits"""
        requete = "SELECT * FROM produits"
        resultats = self.bdd.executer_requete(requete)
        
        produits = []
        if resultats:
            for ligne in resultats:
                produit = Produit(ligne[0], ligne[1], ligne[2], ligne[3], ligne[4])
                produits.append(produit)
        
        return produits
    
    def obtenir_par_id(self, id_produit):
        """Récupère un produit par son ID"""
        requete = "SELECT * FROM produits WHERE id_produit = %s"
        resultats = self.bdd.executer_requete(requete, (id_produit,))
        
        if resultats and len(resultats) > 0:
            ligne = resultats[0]
            return Produit(ligne[0], ligne[1], ligne[2], ligne[3], ligne[4])
        
        return None
    
    def obtenir_par_fournisseur(self, id_fournisseur):
        """Récupère les produits d'un fournisseur"""
        requete = "SELECT * FROM produits WHERE id_fournisseur = %s"
        resultats = self.bdd.executer_requete(requete, (id_fournisseur,))
        
        produits = []
        if resultats:
            for ligne in resultats:
                produit = Produit(ligne[0], ligne[1], ligne[2], ligne[3], ligne[4])
                produits.append(produit)
        
        return produits
    
    def modifier(self, produit):
        """Modifie un produit"""
        requete = """UPDATE produits 
                     SET nom_produit=%s, prix_produit=%s, stock_produit=%s, id_fournisseur=%s
                     WHERE id_produit=%s"""
        parametres = (produit.nom_produit, produit.prix_produit, 
                     produit.stock_produit, produit.id_fournisseur, produit.id_produit)
        
        return self.bdd.executer_modification(requete, parametres)
    
    def supprimer(self, id_produit):
        """Supprime un produit"""
        requete = "DELETE FROM produits WHERE id_produit = %s"
        return self.bdd.executer_modification(requete, (id_produit,))
    
    def obtenir_stock_faible(self, seuil=10):
        """Récupère les produits avec un stock faible"""
        requete = "SELECT * FROM produits WHERE stock_produit <= %s ORDER BY stock_produit ASC"
        resultats = self.bdd.executer_requete(requete, (seuil,))
        
        produits = []
        if resultats:
            for ligne in resultats:
                produit = Produit(ligne[0], ligne[1], ligne[2], ligne[3], ligne[4])
                produits.append(produit)
        
        return produits
