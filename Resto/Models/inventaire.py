from Models.ingredient import Ingredient

class Inventaire:
    def __init__(self, db):
        self.db = db
    
    def get_ingredients(self):
        return Ingredient.get_all(self.db)
    
    def alertes_stock(self):
        ingredients = self.get_ingredients()
        return [ing for ing in ingredients if ing.alerte_stock()]
    
    def ingredients_perimes(self):
        ingredients = self.get_ingredients()
        return [ing for ing in ingredients if ing.est_perime()]
    
    def peut_produire(self, menu_item, quantite):
        """Vérifie si on a assez d'ingrédients pour produire le plat"""
        for ingredient_nom, qte_necessaire in menu_item.recette.items():
            ingredient = Ingredient.get_by_nom(self.db, ingredient_nom)
            if not ingredient:
                return False
            
            qte_totale_necessaire = qte_necessaire * quantite
            if ingredient.stock_kg < qte_totale_necessaire:
                return False
            
            if ingredient.est_perime():
                return False
        
        return True
    
    def consommer_pour_plat(self, menu_item, quantite):
        """Consomme les ingrédients nécessaires pour un plat"""
        for ingredient_nom, qte_necessaire in menu_item.recette.items():
            ingredient = Ingredient.get_by_nom(self.db, ingredient_nom)
            if ingredient:
                qte_totale = qte_necessaire * quantite
                ingredient.retirer(qte_totale)
    
    def reapprovisionner(self, ingredient_nom, quantite_kg):
        ingredient = Ingredient.get_by_nom(self.db, ingredient_nom)
        if ingredient:
            ingredient.stock_kg += quantite_kg
            ingredient.save()
            return True
        return False