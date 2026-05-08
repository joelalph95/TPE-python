from Models.ingredient import Ingredient
from datetime import datetime

class IngredientController:
    def __init__(self, db):
        self.db = db
    
    def add_ingredient(self, nom, stock_kg, seuil_reappro, peremption, prix_kg):
        try:
            peremption_date = datetime.strptime(peremption, "%Y-%m-%d")
            ingredient = Ingredient(
                nom,
                stock_kg,
                seuil_reappro,
                peremption_date,
                prix_kg,
                self.db
            )
            ingredient.save()
            return True
        except Exception as e:
            print(f"Erreur d'ajout de l'ingrédient: {e}")
            return False
            
    def get_all_ingredients(self):
        return Ingredient.get_all(self.db)
    
    def get_ingredient(self, nom):
        return Ingredient.get_by_nom(self.db, nom)
    
    def delete_ingredient(self, nom):
        try:
            ingredient = Ingredient.get_by_nom(self.db, nom)
            if ingredient:
                ingredient.delete()
                return True
            return False
        except Exception as e:
            print(f"Erreur suppression: {e}")
            return False
    
    def get_alertes_stock(self):
        ingredients = self.get_all_ingredients()
        return [
            ing for ing in ingredients
            if ing.alerte_stock() and not ing.est_perime()
        ]
    
    def get_perimes(self):
        ingredients = self.get_all_ingredients()
        return [ing for ing in ingredients if ing.est_perime()]
