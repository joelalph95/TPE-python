from Models.menu_item import MenuItem

class MenuController:
    def __init__(self, db):
        self.db = db
    
    def add_menu_item(self, nom, prix_ht, categorie, recette):
        try:
            menu_item = MenuItem(None, nom, float(prix_ht), categorie, True, recette, self.db)
            menu_item.save()
            return True
        except Exception as e:
            print(f"Erreur ajout menu item: {e}");
            return False
    
    def get_all_menu_items(self):
        return MenuItem.get_all(self.db)
    
    def get_menu_item(self, id):
        return MenuItem.get_by_id(self.db, id)
    
    def delete_menu_item(self, id):
        try:
            menu_item = MenuItem.get_by_id(self.db, id)
            if menu_item:
                menu_item.delete()
                return True
            return False
        except Exception as e:
            print(f"Erreur suppression: {e}")
            return False
    
    def update_recette(self, menu_item_id, recette):
        try:
            menu_item = MenuItem.get_by_id(self.db, menu_item_id)
            if menu_item:
                menu_item.recette = recette
                menu_item.save()
                return True
            return False
        except Exception as e:
            print(f"Erreur mise à jour recette: {e}")
            return False