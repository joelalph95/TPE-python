from Models.Fournisseur_models import FournisseurModel, Fournisseur

class FournisseurController:
    """Contrôleur pour la gestion des fournisseurs"""
    
    def __init__(self, model_fournisseur):
        self.model = model_fournisseur
    
    def ajouter_fournisseur(self, nom):
        """Ajoute un fournisseur"""
        fournisseur = Fournisseur(nom_fournisseur=nom)
        
        if self.model.ajouter(fournisseur):
            return True, f"Fournisseur '{nom}' ajouté avec succès (ID: {fournisseur.id_fournisseur})"
        return False, "Erreur lors de l'ajout du fournisseur"
    
    def afficher_tous(self):
        """Affiche tous les fournisseurs"""
        fournisseurs = self.model.obtenir_tous()
        return fournisseurs
    
    def afficher_par_id(self, id_fournisseur):
        """Affiche un fournisseur"""
        fournisseur = self.model.obtenir_par_id(id_fournisseur)
        return fournisseur
    
    def modifier_fournisseur(self, id_fournisseur, nom=None):
        """Modifie un fournisseur"""
        fournisseur = self.model.obtenir_par_id(id_fournisseur)
        
        if not fournisseur:
            return False, "Fournisseur introuvable"
        
        if nom:
            fournisseur.nom_fournisseur = nom
        
        if self.model.modifier(fournisseur):
            return True, f"Fournisseur {id_fournisseur} modifié avec succès"
        return False, "Erreur lors de la modification"
    
    def supprimer_fournisseur(self, id_fournisseur):
        """Supprime un fournisseur"""
        if self.model.supprimer(id_fournisseur):
            return True, f"Fournisseur {id_fournisseur} supprimé avec succès"
        return False, "Erreur lors de la suppression"
    
    def obtenir_nombre_produits(self, id_fournisseur):
        """Obtient le nombre de produits d'un fournisseur"""
        return self.model.obtenir_nombre_produits(id_fournisseur)
