from models.Connexion_base import *

class LigneCommande_model:
    def __init__(self, id_ligne, id_produit, id_commande, quantite):
        self._id_ligne = id_ligne
        self._id_produit = id_produit
        self._id_commande = id_commande
        self._quantite = quantite

    def _get_id_ligne(self):
        return self._id_ligne
    def _set_id_ligne(self, id_ligne):
        self._id_ligne = id_ligne

    def _get_id_produit(self):
        return self._id_produit
    def _set_id_produit(self, id_produit):
        self._id_produit = id_produit

    def _get_id_commande(self):
        return self._id_commande
    def _set_id_commande(self, id_commande):
        self._id_commande = id_commande

    def _get_quantite(self):
        return self._quantite
    def _set_quantite(self, quantite):
        self._quantite = quantite

    id_ligne = property(_get_id_ligne, _set_id_ligne)
    id_produit = property(_get_id_produit, _set_id_produit)
    id_commande = property(_get_id_commande, _set_id_commande)
    quantite = property(_get_quantite, _set_quantite)

    def create(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "INSERT INTO Lignes_de_commande (id_produit, id_commande, quantite) VALUES (?, ?, ?)"
            valeurs = (self.id_produit, self.id_commande, self.quantite)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la création de la ligne de commande: {e}")
        finally:
            pass

    def read_all(self):
        liste_lignes = []
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = """SELECT lc.*, p.nom as nom_produit, p.prix 
                           FROM Lignes_de_commande lc 
                           JOIN Produits p ON lc.id_produit = p.id_produit"""
            mon_curseur.execute(chaine_req)
            liste_lignes = mon_curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de la lecture des lignes de commande: {e}")
        finally:
            pass
        return liste_lignes

    def read_by_commande(self, id_commande):
        liste_lignes = []
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = """SELECT lc.*, p.nom as nom_produit, p.prix 
                           FROM Lignes_de_commande lc 
                           JOIN Produits p ON lc.id_produit = p.id_produit
                           WHERE lc.id_commande = ?"""
            valeurs = (id_commande,)
            mon_curseur.execute(chaine_req, valeurs)
            liste_lignes = mon_curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de la lecture des lignes de commande: {e}")
        finally:
            pass
        return liste_lignes
    
    def update(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "UPDATE Lignes_de_commande SET id_produit = ?, id_commande = ?, quantite = ? WHERE id_ligne = ?"
            valeurs = (self.id_produit, self.id_commande, self.quantite, self.id_ligne)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la mise à jour de la ligne de commande: {e}")
        finally:
            pass

    def delete(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "DELETE FROM Lignes_de_commande WHERE id_ligne = ?"
            valeurs = (self.id_ligne,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la suppression de la ligne de commande: {e}")
        finally:
            pass