import sqlite3

class BiblioModel:  
    def __init__(self, db_name="bibliotheque.db"):  
        self.conn = sqlite3.connect(db_name)    
        self.cursor = self.conn.cursor()        
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS livres (
                id_livre INTEGER PRIMARY KEY AUTOINCREMENT,
                titre_livre TEXT NOT NULL,
                categorie TEXT NOT NULL
            )
        """)
        
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS membres (
                id_membre INTEGER PRIMARY KEY AUTOINCREMENT,
                nom_membre TEXT NOT NULL,
                contact_membre TEXT NOT NULL
            )
        """)
        
        self.cursor.execute(""" 
            CREATE TABLE IF NOT EXISTS emprunt (
                id_emprunt INTEGER PRIMARY KEY AUTOINCREMENT,
                date_emprunt date,
                id_livre INTEGER,
                id_membre INTEGER,
                FOREIGN KEY(id_livre) REFERENCES livres(id_livre),
                FOREIGN KEY(id_membre) REFERENCES membres(id_membre)
            )            
        """)
        self.conn.commit() 
    
    def create(self, titre_livre, categorie):  
        self.cursor.execute("INSERT INTO livres (titre_livre, categorie) VALUES (?, ?)", (titre_livre, categorie))
        self.conn.commit()
    
    def read(self):
        self.cursor.execute("SELECT * FROM livres")
        return self.cursor.fetchall()  
    
    def update(self, id_livre, titre_livre, categorie):
        self.cursor.execute("UPDATE livres SET titre_livre = ?, categorie = ? WHERE id_livre = ?", (titre_livre, categorie, id_livre))
        self.conn.commit()
        
    def delete(self, id_livre):  
        self.cursor.execute("DELETE FROM livres WHERE id_livre = ?", (id_livre,))
        self.conn.commit()
        
    def ajouterMembre(self, nom_membre, contact_membre) :
        self.cursor.execute("INSERT INTO membres (nom_membre, contact_membre) VALUES (?, ?)", (nom_membre, contact_membre))
        self.conn.commit()
        
    def afficheMembre(self) :
        self.cursor.execute("SELECT * FROM membres")
        return self.cursor.fetchall()
    
    def efface(self, id_membre) :
        self.cursor.execute("DELETE FROM membres WHERE id_membre = ?", (id_membre,))
        self.conn.commit()
        
    def emprunter(self, date_emprunt, id_livre, id_membre) :
        self.cursor.execute("INSERT INTO emprunt (date_emprunt, id_livre, id_membre) VALUES (?, ?, ?)", (date_emprunt, id_livre, id_membre))
        self.conn.commit()
      
    def effaceM(self, id_emprunt) :
        self.cursor.execute("DELETE FROM emprunt WHERE id_emprunt = ?", (id_emprunt,))
        self.conn.commit() 
        
    def regarder(self) :
        self.cursor.execute("SELECT * FROM emprunt")
        return self.cursor.fetchall()
    

    def close(self): 
        self.conn.close()