from Models.cuisine import Cuisine
from Models.commande import Commande

class CuisineController:
    def __init__(self, db):
        self.db = db
        self.cuisine = Cuisine(db)
    
    def get_file_attente(self):
        return self.cuisine.get_file_attente()
    
    def peut_ajouter(self):
        return self.cuisine.peut_ajouter()
    
    def ajouter_commande(self, commande):
        return self.cuisine.ajouter_commande(commande)
    
    def marquer_prete(self, commande_id):
        return self.cuisine.marquer_prete(commande_id)
    
    def taille_file(self):
        return self.cuisine.taille_file()
    
    def get_commande_en_preparation(self, commande_id):
        file_attente = self.get_file_attente()
        for cmd_id, ordre in file_attente:
            if cmd_id == commande_id:
                return Commande.get_by_id(self.db, cmd_id)
        return None