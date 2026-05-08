import sqlite3
from datetime import datetime

class Ingredient:
    def __init__(self, nom, stock_kg, seuil_reappro, peremption, prix_kg, db):
        self.nom = nom
        self.stock_kg = stock_kg
        self.seuil_reappro = seuil_reappro
        self.peremption = peremption if isinstance(peremption, datetime) else datetime.fromisoformat(peremption)
        self.prix_kg = prix_kg
        self.db = db
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        try:
            # peremption.isoformat = transforme en string le format datetime
            # sqlite sait stocker seulem du texte, nbr donc indispensable date => texte
            cursor.execute('''
                INSERT INTO ingredients (nom, stock_kg, seuil_reappro, peremption, prix_kg)
                VALUES (?, ?, ?, ?, ?)''', (self.nom, self.stock_kg, self.seuil_reappro, self.peremption.isoformat(), self.prix_kg))
            conn.commit()
        # si l'ingredient existe deja
        except sqlite3.IntegrityError:
            cursor.execute('''
                UPDATE ingredients SET stock_kg=?, seuil_reappro=?, peremption=?, prix_kg=? WHERE nom=? ''', (self.stock_kg, self.seuil_reappro, self.peremption.isoformat(), self.prix_kg, self.nom))
            conn.commit()
        finally:
            self.db.close()
    
    def retirer(self, kg):
        if kg <= self.stock_kg:
            self.stock_kg -= kg
            self.save()
            return True
        return False
    
    def alerte_stock(self):
        return self.stock_kg < self.seuil_reappro
    
    def est_perime(self, date=None):
        date = date or datetime.now()
        return self.peremption < date
    
    @staticmethod
    def get_all(db):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM ingredients')
        rows = cursor.fetchall()
        db.close()
        return [Ingredient(row['nom'], row['stock_kg'], row['seuil_reappro'], row['peremption'], row['prix_kg'], db) for row in rows]
    
    @staticmethod
    def get_by_nom(db, nom):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM ingredients WHERE nom=?', (nom,))
        row = cursor.fetchone()
        db.close()
        if row:
            return Ingredient(row['nom'], row['stock_kg'], row['seuil_reappro'], row['peremption'], row['prix_kg'], db)
        return None
    
    def delete(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM ingredients WHERE nom=?', (self.nom,))
        conn.commit()
        self.db.close()