from Models.menu_item import MenuItem

class LigneCommande:
    def __init__(self, id, commande_id, menu_item_id, quantite, db):
        self.id = id
        self.commande_id = commande_id
        self.menu_item_id = menu_item_id
        self.quantite = quantite
        self.db = db
        self._menu_item = None
    
    @property
    def menu_item(self):
        if self._menu_item is None:
            self._menu_item = MenuItem.get_by_id(self.db, self.menu_item_id)
        return self._menu_item
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO lignes_commande (commande_id, menu_item_id, quantite)
                VALUES (?, ?, ?)
            ''', (self.commande_id, self.menu_item_id, self.quantite))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE lignes_commande 
                SET commande_id=?, menu_item_id=?, quantite=?
                WHERE id=?
            ''', (self.commande_id, self.menu_item_id, self.quantite, self.id))
        
        conn.commit()
        self.db.close()
    
    def sous_total(self):
        return self.menu_item.prix_ht * self.quantite
    
    @staticmethod
    def get_by_commande(db, commande_id):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM lignes_commande WHERE commande_id=?', (commande_id,))
        rows = cursor.fetchall()
        db.close()
        return [LigneCommande(row['id'], row['commande_id'], row['menu_item_id'],
                             row['quantite'], db) for row in rows]