class MenuItem:
    def __init__(self, id, nom, prix_ht, categorie, disponible, recette, db):
        self.id = id
        self.nom = nom
        self.prix_ht = prix_ht
        self.categorie = categorie
        self.disponible = disponible
        self.recette = recette  
        self.db = db
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO menu_items (nom, prix_ht, categorie, disponible)
                VALUES (?, ?, ?, ?)
            ''', (self.nom, self.prix_ht, self.categorie, self.disponible))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE menu_items 
                SET nom=?, prix_ht=?, categorie=?, disponible=?
                WHERE id=?
            ''', (self.nom, self.prix_ht, self.categorie, self.disponible, self.id))
        
        
        cursor.execute('DELETE FROM recettes WHERE menu_item_id=?', (self.id,))
        for ingredient_nom, quantite in self.recette.items():
            cursor.execute('''
                INSERT INTO recettes (menu_item_id, ingredient_nom, quantite)
                VALUES (?, ?, ?)
            ''', (self.id, ingredient_nom, quantite))
        
        conn.commit()
        self.db.close()
    
    @staticmethod
    def get_all(db):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM menu_items')
        rows = cursor.fetchall()
        
        items = []
        for row in rows:
            cursor.execute('SELECT ingredient_nom, quantite FROM recettes WHERE menu_item_id=?', 
                          (row['id'],))
            recette_rows = cursor.fetchall()
            recette = {r['ingredient_nom']: r['quantite'] for r in recette_rows}
            
            items.append(MenuItem(row['id'], row['nom'], row['prix_ht'], 
                                 row['categorie'], row['disponible'], recette, db))
        
        db.close()
        return items
    
    @staticmethod
    def get_by_id(db, id):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM menu_items WHERE id=?', (id,))
        row = cursor.fetchone()
        
        if row:
            cursor.execute('SELECT ingredient_nom, quantite FROM recettes WHERE menu_item_id=?', 
                          (row['id'],))
            recette_rows = cursor.fetchall()
            recette = {r['ingredient_nom']: r['quantite'] for r in recette_rows}
            
            db.close()
            return MenuItem(row['id'], row['nom'], row['prix_ht'], 
                           row['categorie'], row['disponible'], recette, db)
        
        db.close()
        return None
    
    def delete(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM menu_items WHERE id=?', (self.id,))
        conn.commit()
        self.db.close()