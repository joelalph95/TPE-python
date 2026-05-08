from models.Connexion_base import *

class Produit_model:
    def __init__(self, id_produit, nom, prix, stock, id_fournisseur):
        self._id_produit = id_produit
        self._nom = nom
        self._prix = prix
        self._stock = stock
        self._id_fournisseur = id_fournisseur

    def _get_id_produit(self):
        return self._id_produit
    def _set_id_produit(self, id_produit):
        self._id_produit = id_produit

    def _get_nom(self):
        return self._nom
    def _set_nom(self, nom):
        self._nom = nom

    def _get_prix(self):
        return self._prix
    def _set_prix(self, prix):
        self._prix = prix

    def _get_stock(self):
        return self._stock
    def _set_stock(self, stock):
        self._stock = stock

    def _get_id_fournisseur(self):
        return self._id_fournisseur
    def _set_id_fournisseur(self, id_fournisseur):
        self._id_fournisseur = id_fournisseur

    id_produit = property(_get_id_produit, _set_id_produit)
    nom = property(_get_nom, _set_nom)
    prix = property(_get_prix, _set_prix)
    stock = property(_get_stock, _set_stock)
    id_fournisseur = property(_get_id_fournisseur, _set_id_fournisseur)

    def create(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "INSERT INTO Produits (nom, prix, stock, id_fournisseur) VALUES (?, ?, ?, ?)"
            valeurs = (self.nom, self.prix, self.stock, self.id_fournisseur)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la création du produit: {e}")
        finally:
            pass

    def read_all(self):
        liste_produits = []
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = """SELECT p.*, f.nom as nom_fournisseur 
                           FROM Produits p 
                           LEFT JOIN Fournisseurs f ON p.id_fournisseur = f.id_fournisseur"""
            mon_curseur.execute(chaine_req)
            liste_produits = mon_curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de la lecture des produits: {e}")
        finally:
            pass
        return liste_produits
    
    def update(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "UPDATE Produits SET nom = ?, prix = ?, stock = ?, id_fournisseur = ? WHERE id_produit = ?"
            valeurs = (self.nom, self.prix, self.stock, self.id_fournisseur, self.id_produit)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la mise à jour du produit: {e}")
        finally:
            pass

    def delete(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "DELETE FROM Produits WHERE id_produit = ?"
            valeurs = (self.id_produit,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la suppression du produit: {e}")
        finally:
            pass