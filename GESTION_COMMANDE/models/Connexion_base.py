import sqlite3

class ConnexionBase:
    _connexion = None
    
    @classmethod
    def get_connexion(cls):
        if cls._connexion is None:
            cls._connexion = sqlite3.connect('gestion_commandes.db')
            cls._connexion.row_factory = sqlite3.Row
        return cls._connexion
        
    @classmethod
    def initialize_db(cls):
        connex = cls.get_connexion()
        curseur = connex.cursor()

        # Table Fournisseurs
        curseur.execute('''CREATE TABLE IF NOT EXISTS Fournisseurs(
            id_fournisseur INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL
        )''')

        # Table Livreurs
        curseur.execute('''CREATE TABLE IF NOT EXISTS Livreurs(
            id_livreur INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            contact TEXT NOT NULL
        )''')

        # Table Produits
        curseur.execute('''CREATE TABLE IF NOT EXISTS Produits(
            id_produit INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prix REAL NOT NULL,
            stock INTEGER NOT NULL,
            id_fournisseur INTEGER,
            FOREIGN KEY (id_fournisseur) REFERENCES Fournisseurs(id_fournisseur)
        )''')

        # Table Commandes
        curseur.execute('''CREATE TABLE IF NOT EXISTS Commandes(
            id_commande INTEGER PRIMARY KEY AUTOINCREMENT,
            id_client INTEGER NOT NULL,
            date_commande DATE NOT NULL,
            est_livre BOOLEAN NOT NULL DEFAULT 0,
            id_livreur INTEGER,
            FOREIGN KEY (id_livreur) REFERENCES Livreurs(id_livreur)
        )''')

        # Table Lignes_de_commande
        curseur.execute('''CREATE TABLE IF NOT EXISTS Lignes_de_commande(
            id_ligne INTEGER PRIMARY KEY AUTOINCREMENT,
            id_produit INTEGER NOT NULL,
            id_commande INTEGER NOT NULL,
            quantite INTEGER NOT NULL,
            FOREIGN KEY (id_produit) REFERENCES Produits(id_produit),
            FOREIGN KEY (id_commande) REFERENCES Commandes(id_commande)
        )''')
        
        connex.commit()