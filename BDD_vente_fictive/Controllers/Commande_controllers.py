from Models.Commande_models import CommandeModel, Commande
from datetime import date

class CommandeController:
    """Contrôleur pour la gestion des commandes"""
    
    def __init__(self, model_commande):
        self.model = model_commande
    
    def creer_commande(self, id_client, id_livreur=None):
        """Crée une nouvelle commande"""
        commande = Commande(id_client=id_client, date_commande=date.today(), 
                          est_livre=False, id_livreur=id_livreur)
        
        if self.model.ajouter(commande):
            return True, f"Commande créée avec succès (ID: {commande.id_commande})", commande.id_commande
        return False, "Erreur lors de la création de la commande", None
    
    def afficher_tous(self):
        """Affiche toutes les commandes"""
        commandes = self.model.obtenir_tous()
        return commandes
    
    def afficher_par_id(self, id_commande):
        """Affiche une commande"""
        commande = self.model.obtenir_par_id(id_commande)
        return commande
    
    def afficher_par_client(self, id_client):
        """Affiche les commandes d'un client"""
        commandes = self.model.obtenir_par_client(id_client)
        return commandes
    
    def afficher_non_livrees(self):
        """Affiche toutes les commandes non livrées"""
        commandes = self.model.obtenir_non_livrees()
        return commandes
    
    def marquer_livree(self, id_commande, id_livreur=None):
        """Marque une commande comme livrée"""
        commande = self.model.obtenir_par_id(id_commande)
        
        if not commande:
            return False, "Commande introuvable"
        
        if commande.est_livre:
            return False, "Cette commande est déjà livrée"
        
        if self.model.marquer_livree(id_commande, id_livreur):
            return True, f"Commande {id_commande} marquée comme livrée"
        return False, "Erreur lors de la mise à jour"
    
    def modifier_commande(self, id_commande, id_client=None, id_livreur=None, est_livre=None):
        """Modifie une commande"""
        commande = self.model.obtenir_par_id(id_commande)
        
        if not commande:
            return False, "Commande introuvable"
        
        if id_client:
            commande.id_client = id_client
        if id_livreur:
            commande.id_livreur = id_livreur
        if est_livre is not None:
            commande.est_livre = est_livre
        
        if self.model.modifier(commande):
            return True, f"Commande {id_commande} modifiée avec succès"
        return False, "Erreur lors de la modification"
    
    def supprimer_commande(self, id_commande):
        """Supprime une commande"""
        if self.model.supprimer(id_commande):
            return True, f"Commande {id_commande} supprimée avec succès"
        return False, "Erreur lors de la suppression"
    
    def obtenir_nombre_commandes(self):
        """Obtient le nombre total de commandes"""
        return self.model.obtenir_nombre_commandes()
