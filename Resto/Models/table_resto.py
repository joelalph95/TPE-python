import sqlite3

class TableResto:
    def __init__(self, numero, capacite, occupee, db):
        self.numero = numero
        self.capacite = capacite
        self.occupee = occupee
        self.db = db
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO tables (numero, capacite, occupee)
                VALUES (?, ?, ?)
            ''', (self.numero, self.capacite, self.occupee))
            conn.commit()
        except sqlite3.IntegrityError:
            cursor.execute('''
                UPDATE tables 
                SET capacite=?, occupee=?
                WHERE numero=?
            ''', (self.capacite, self.occupee, self.numero))
            conn.commit()
        finally:
            self.db.close()
    
    def peut_accueillir(self, nombre_personnes):
        return not self.occupee and self.capacite >= nombre_personnes
    
    def placer_clients(self):
        self.occupee = True
        self.save()
    
    def liberer(self):
        self.occupee = False
        self.save()
    
    @staticmethod
    def get_all(db):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tables ORDER BY numero')
        rows = cursor.fetchall()
        db.close()
        return [TableResto(row['numero'], row['capacite'], row['occupee'], db) for row in rows]
    
    @staticmethod
    def get_by_numero(db, numero):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tables WHERE numero=?', (numero,))
        row = cursor.fetchone()
        db.close()
        if row:
            return TableResto(row['numero'], row['capacite'], row['occupee'], db)
        return None
    
    def delete(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tables WHERE numero=?', (self.numero,))
        conn.commit()
        self.db.close()