class Cuisine:
    def __init__(self, db):
        self.db = db
        self.max_commandes = 5
    
    def get_file_attente(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT commande_id, ordre FROM cuisine 
            ORDER BY ordre
        ''')
        rows = cursor.fetchall()
        self.db.close()
        return [(row['commande_id'], row['ordre']) for row in rows]
    
    def peut_ajouter(self):
        file = self.get_file_attente()
        return len(file) < self.max_commandes
    
    def ajouter_commande(self, commande):
        if not self.peut_ajouter():
            return False
        
        conn = self.db.connect()
        cursor = conn.cursor()
        
        cursor.execute('SELECT MAX(ordre) as max_ordre FROM cuisine')
        result = cursor.fetchone()
        prochain_ordre = (result['max_ordre'] or 0) + 1
        
        cursor.execute('''
            INSERT INTO cuisine (commande_id, ordre)
            VALUES (?, ?)
        ''', (commande.id, prochain_ordre))
        
        conn.commit()
        self.db.close()
        return True
    
    def marquer_prete(self, commande_id):
        conn = self.db.connect()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM cuisine WHERE commande_id=?', (commande_id,))
        
        cursor.execute('UPDATE commandes SET etat=? WHERE id=?', ('prête', commande_id))
        
        conn.commit()
        self.db.close()
        return True
    
    def taille_file(self):
        return len(self.get_file_attente())