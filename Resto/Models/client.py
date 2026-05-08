class Client:
    def __init__(self, id, nom, nombre_personnes, db):
        self.id = id
        self.nom = nom
        self.nombre_personnes = nombre_personnes
        self.db = db
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO clients (nom, nombre_personnes)
                VALUES (?, ?)
            ''', (self.nom, self.nombre_personnes))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE clients 
                SET nom=?, nombre_personnes=?
                WHERE id=?
            ''', (self.nom, self.nombre_personnes, self.id))
        
        conn.commit()
        self.db.close()
    
    @staticmethod
    def get_all(db):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM clients')
        rows = cursor.fetchall()
        db.close()
        return [Client(row['id'], row['nom'], row['nombre_personnes'], db) for row in rows]
    
    @staticmethod
    def get_by_id(db, id):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM clients WHERE id=?', (id,))
        row = cursor.fetchone()
        db.close()
        if row:
            return Client(row['id'], row['nom'], row['nombre_personnes'], db)
        return None