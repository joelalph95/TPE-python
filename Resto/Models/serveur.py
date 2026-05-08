class Serveur:
    def __init__(self, id, nom, db):
        self.id = id
        self.nom = nom
        self.db = db
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('INSERT INTO serveurs (nom) VALUES (?)', (self.nom,))
            self.id = cursor.lastrowid
        else:
            cursor.execute('UPDATE serveurs SET nom=? WHERE id=?', (self.nom, self.id))
        
        conn.commit()
        self.db.close()
    
    @staticmethod
    def get_all(db):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM serveurs')
        rows = cursor.fetchall()
        db.close()
        return [Serveur(row['id'], row['nom'], db) for row in rows]
    
    @staticmethod
    def get_by_id(db, id):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM serveurs WHERE id=?', (id,))
        row = cursor.fetchone()
        db.close()
        if row:
            return Serveur(row['id'], row['nom'], db)
        return None