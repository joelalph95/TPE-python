from Models.table_resto import TableResto
from Models.menu_item import MenuItem
from Models.inventaire import Inventaire
from Models.cuisine import Cuisine

class Restaurant:
    def __init__(self, nom, db):
        self.nom = nom
        self.db = db
        self.inventaire = Inventaire(db)
        self.cuisine = Cuisine(db)
    
    def get_tables(self):
        return TableResto.get_all(self.db)
    
    def get_menu(self):
        return MenuItem.get_all(self.db)
    
    def ajouter_table(self, table):
        table.save()
    
    def ajouter_menu_item(self, menu_item):
        menu_item.save()
    
    def trouver_table_libre(self, nombre_personnes):
        tables = self.get_tables()
        for table in tables:
            if table.peut_accueillir(nombre_personnes):
                return table
        return None
    
    def get_stats(self):
        """Retourne des statistiques du restaurant"""
        conn = self.db.connect()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) as total FROM commandes')
        nb_commandes = cursor.fetchone()['total']
        
        cursor.execute('''
            SELECT SUM(lc.quantite * mi.prix_ht * 1.2) as total_ttc
            FROM lignes_commande lc
            JOIN menu_items mi ON lc.menu_item_id = mi.id
            JOIN commandes c ON lc.commande_id = c.id
            WHERE c.etat = 'payée'
        ''')
        revenus = cursor.fetchone()['total_ttc'] or 0
        
        cursor.execute('SELECT COUNT(*) as occupees FROM tables WHERE occupee=1')
        tables_occupees = cursor.fetchone()['occupees']
        
        self.db.close()
        
        return {
            'nb_commandes': nb_commandes,
            'revenus_ttc': revenus,
            'tables_occupees': tables_occupees,
            'alertes_stock': len(self.inventaire.alertes_stock()),
            'file_cuisine': self.cuisine.taille_file()
        }