from Models.commande import Commande
from Models.ligne_commande import LigneCommande
from Models.menu_item import MenuItem
from Models.inventaire import Inventaire
from datetime import datetime

class CommandeController:
    def __init__(self, db):
        self.db = db
        self.inventaire = Inventaire(db)
    
    def create_commande(self, client_nom, table_numero):
        try:
            commande = Commande(None, client_nom, datetime.now(), table_numero, "en cours", [], self.db)
            commande.save()
            return commande
        except Exception as e:
            print(f"Erreur création commande: {e}")
            return None
    
    def add_plat_to_commande(self, commande_id, menu_item_id, quantite):
        try:
            commande = Commande.get_by_id(self.db, commande_id)
            menu_item = MenuItem.get_by_id(self.db, menu_item_id)
            
            if not commande or not menu_item:
                return False, "Commande ou plat introuvable"
            
            
            if not self.inventaire.peut_produire(menu_item, quantite):
                return False, "Stock insuffisant pour ce plat"
            
        
            ligne = LigneCommande(None, commande_id, menu_item_id, quantite, self.db)
            ligne.save()
            
            return True, "Plat ajouté"
        except Exception as e:
            print(f"Erreur ajout plat: {e}")
            return False, str(e)
    
    def get_all_commandes(self):
        return Commande.get_all(self.db)
    
    def get_commande(self, commande_id):
        return Commande.get_by_id(self.db, commande_id)
    
    def calculer_total_ht(self, commande_id):
        commande = Commande.get_by_id(self.db, commande_id)
        if commande:
            return commande.total_ht()
        return 0.0
    
    def calculer_total_ttc(self, commande_id):
        total_ht = self.calculer_total_ht(commande_id)
        
        
        if total_ht > 150:
            total_ht *= 0.9
        
        
        return total_ht * 1.2
    
    def envoyer_cuisine(self, commande_id, cuisine):
        try:
            commande = Commande.get_by_id(self.db, commande_id)
            if commande:
                return commande.envoyer_cuisine(cuisine, self.inventaire)
            return False
        except Exception as e:
            print(f"Erreur envoi cuisine: {e}")
            return False
    
    def payer_commande(self, commande_id):
        try:
            commande = Commande.get_by_id(self.db, commande_id)
            if commande:
                return commande.payer()
            return False
        except Exception as e:
            print(f"Erreur paiement: {e}")
            return False