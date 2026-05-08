import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="restaurant.db"):
        self.db_name = db_name
        self.conn = None
        self.init_database()
    
    def connect(self):
        self.conn = sqlite3.connect(self.db_name)
        self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def close(self):
        if self.conn:
            self.conn.close()
    
    def init_database(self):
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ingredients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT UNIQUE NOT NULL,
                stock_kg REAL NOT NULL,
                seuil_reappro REAL NOT NULL,
                peremption TEXT NOT NULL,
                prix_kg REAL NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS menu_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT UNIQUE NOT NULL,
                prix_ht REAL NOT NULL,
                categorie TEXT NOT NULL,
                disponible BOOLEAN DEFAULT 1
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS recettes (
                menu_item_id INTEGER,
                ingredient_nom TEXT,
                quantite REAL NOT NULL,
                PRIMARY KEY (menu_item_id, ingredient_nom),
                FOREIGN KEY (menu_item_id) REFERENCES menu_items(id) ON DELETE CASCADE,
                FOREIGN KEY (ingredient_nom) REFERENCES ingredients(nom) ON DELETE CASCADE
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tables (
                numero INTEGER PRIMARY KEY,
                capacite INTEGER NOT NULL,
                occupee BOOLEAN DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                nombre_personnes INTEGER NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS serveurs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS commandes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                client_nom TEXT NOT NULL,
                date TEXT NOT NULL,
                table_numero INTEGER,
                etat TEXT DEFAULT 'en cours',
                FOREIGN KEY (table_numero) REFERENCES tables(numero)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS lignes_commande (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                commande_id INTEGER,
                menu_item_id INTEGER,
                quantite INTEGER NOT NULL,
                FOREIGN KEY (commande_id) REFERENCES commandes(id) ON DELETE CASCADE,
                FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cuisine (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                commande_id INTEGER UNIQUE,
                ordre INTEGER,
                FOREIGN KEY (commande_id) REFERENCES commandes(id) ON DELETE CASCADE
            )
        ''')
        
        conn.commit()
        self.close()