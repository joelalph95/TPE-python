from datetime import datetime
from Models.ligne_commande import LigneCommande
from Models.table_resto import TableResto

class Commande:
    def __init__(self, id, client_nom, date, table_numero, etat, lignes, db):
        self.id = id
        self.client_nom = client_nom
        self.date = date if isinstance(date, datetime) else datetime.fromisoformat(date)
        self.table_numero = table_numero
        self.etat = etat  # "en cours", "en cuisine", "prête", "payée"
        self.lignes = lignes  # Liste de LigneCommande
        self.db = db
    
    def save(self):
        conn = self.db.connect()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO commandes (client_nom, date, table_numero, etat)
                VALUES (?, ?, ?, ?)
            ''', (self.client_nom, self.date.isoformat(), self.table_numero, self.etat))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE commandes 
                SET client_nom=?, date=?, table_numero=?, etat=?
                WHERE id=?
            ''', (self.client_nom, self.date.isoformat(), self.table_numero, self.etat, self.id))
        
        conn.commit()
        self.db.close()
    
    def ajouter_ligne(self, ligne):
        self.lignes.append(ligne)
    
    def total_ht(self):
        total = 0.0
        for ligne in self.lignes:
            total += ligne.sous_total()
        return total
    
    def total_ttc(self):
        total_ht = self.total_ht()
        if total_ht > 150:
            total_ht *= 0.9
        return total_ht * 1.2
    
    def envoyer_cuisine(self, cuisine, inventaire):
        for ligne in self.lignes:
            if not inventaire.peut_produire(ligne.menu_item, ligne.quantite):
                return False
        
        for ligne in self.lignes:
            inventaire.consommer_pour_plat(ligne.menu_item, ligne.quantite)
        
        if cuisine.peut_ajouter():
            cuisine.ajouter_commande(self)
            self.etat = "en cuisine"
            self.save()
            return True
        return False
    
    def payer(self):
        if self.etat == "prête":
            self.etat = "payée"
            self.save()
            
            if self.table_numero:
                table = TableResto.get_by_numero(self.db, self.table_numero)
                if table:
                    table.liberer()
            return True
        return False
    
    @staticmethod
    def get_all(db):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM commandes ORDER BY date DESC')
        rows = cursor.fetchall()
        
        commandes = []
        for row in rows:
            lignes = LigneCommande.get_by_commande(db, row['id'])
            commandes.append(Commande(row['id'], row['client_nom'], row['date'],
                                     row['table_numero'], row['etat'], lignes, db))
        
        db.close()
        return commandes
    
    @staticmethod
    def get_by_id(db, id):
        conn = db.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM commandes WHERE id=?', (id,))
        row = cursor.fetchone()
        
        if row:
            lignes = LigneCommande.get_by_commande(db, row['id'])
            db.close()
            return Commande(row['id'], row['client_nom'], row['date'],
                           row['table_numero'], row['etat'], lignes, db)
        
        db.close()
        return None