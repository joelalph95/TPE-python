from Models.Produit_models import ProduitModel, Produit

class ProduitController:
    """Contrôleur pour la gestion des produits"""
    
    def __init__(self, model_produit):
        self.model = model_produit
    
    def ajouter_produit(self, nom, prix, stock, id_fournisseur):
        """Ajoute un produit"""
        produit = Produit(nom_produit=nom, prix_produit=prix, 
                         stock_produit=stock, id_fournisseur=id_fournisseur)
        
        if self.model.ajouter(produit):
            return True, f"Produit '{nom}' ajouté avec succès (ID: {produit.id_produit})"
        return False, "Erreur lors de l'ajout du produit"
    
    def afficher_tous(self):
        """Affiche tous les produits"""
        produits = self.model.obtenir_tous()
        return produits
    
    def afficher_par_id(self, id_produit):
        """Affiche un produit"""
        produit = self.model.obtenir_par_id(id_produit)
        return produit
    
    def afficher_par_fournisseur(self, id_fournisseur):
        """Affiche les produits d'un fournisseur"""
        produits = self.model.obtenir_par_fournisseur(id_fournisseur)
        return produits
    
    def modifier_produit(self, id_produit, nom=None, prix=None, stock=None, id_fournisseur=None):
        """Modifie un produit"""
        produit = self.model.obtenir_par_id(id_produit)
        
        if not produit:
            return False, "Produit introuvable"
        
        if nom:
            produit.nom_produit = nom
        if prix is not None:
            produit.prix_produit = prix
        if stock is not None:
            produit.stock_produit = stock
        if id_fournisseur:
            produit.id_fournisseur = id_fournisseur
        
        if self.model.modifier(produit):
            return True, f"Produit {id_produit} modifié avec succès"
        return False, "Erreur lors de la modification"
    
    def supprimer_produit(self, id_produit):
        """Supprime un produit"""
        if self.model.supprimer(id_produit):
            return True, f"Produit {id_produit} supprimé avec succès"
        return False, "Erreur lors de la suppression"
    
    def afficher_stock_faible(self, seuil=10):
        """Affiche les produits avec stock faible"""
        produits = self.model.obtenir_stock_faible(seuil)
        return produits
    
    def reduire_stock(self, id_produit, quantite):
        """Réduit le stock d'un produit"""
        produit = self.model.obtenir_par_id(id_produit)
        
        if not produit:
            return False, "Produit introuvable"
        
        if produit.stock_produit < quantite:
            return False, f"Stock insuffisant (disponible: {produit.stock_produit})"
        
        produit.stock_produit -= quantite
        if self.model.modifier(produit):
            return True, f"Stock réduit de {quantite} unité(s)"
        return False, "Erreur lors de la modification du stock"
