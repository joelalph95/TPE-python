from Models.Livreur_models import LivreurModel, Livreur

class LivreurController:
    """Contrôleur pour la gestion des livreurs"""
    
    def __init__(self, model_livreur):
        self.model = model_livreur
    
    def ajouter_livreur(self, nom, contact):
        """Ajoute un livreur"""
        livreur = Livreur(nom_livreur=nom, contact_livreur=contact)
        
        if self.model.ajouter(livreur):
            return True, f"Livreur '{nom}' ajouté avec succès (ID: {livreur.id_livreur})"
        return False, "Erreur lors de l'ajout du livreur"
    
    def afficher_tous(self):
        """Affiche tous les livreurs"""
        livreurs = self.model.obtenir_tous()
        return livreurs
    
    def afficher_par_id(self, id_livreur):
        """Affiche un livreur"""
        livreur = self.model.obtenir_par_id(id_livreur)
        return livreur
    
    def modifier_livreur(self, id_livreur, nom=None, contact=None):
        """Modifie un livreur"""
        livreur = self.model.obtenir_par_id(id_livreur)
        
        if not livreur:
            return False, "Livreur introuvable"
        
        if nom:
            livreur.nom_livreur = nom
        if contact:
            livreur.contact_livreur = contact
        
        if self.model.modifier(livreur):
            return True, f"Livreur {id_livreur} modifié avec succès"
        return False, "Erreur lors de la modification"
    
    def supprimer_livreur(self, id_livreur):
        """Supprime un livreur"""
        if self.model.supprimer(id_livreur):
            return True, f"Livreur {id_livreur} supprimé avec succès"
        return False, "Erreur lors de la suppression"
    
    def obtenir_nombre_livraisons(self, id_livreur):
        """Obtient le nombre de livraisons d'un livreur"""
        return self.model.obtenir_nombre_livraisons(id_livreur)
