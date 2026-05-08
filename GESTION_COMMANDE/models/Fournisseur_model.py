from models.Connexion_base import *

class Fournisseur_model:
    def __init__(self, id_fournisseur, nom):
        self._id_fournisseur = id_fournisseur
        self._nom = nom

    def _get_id_fournisseur(self):
        return self._id_fournisseur
    def _set_id_fournisseur(self, id_fournisseur):
        self._id_fournisseur = id_fournisseur

    def _get_nom(self):
        return self._nom
    def _set_nom(self, nom):
        self._nom = nom

    id_fournisseur = property(_get_id_fournisseur, _set_id_fournisseur)
    nom = property(_get_nom, _set_nom)

    def create(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "INSERT INTO Fournisseurs (nom) VALUES (?)"
            valeurs = (self.nom,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la création du fournisseur: {e}")
        finally:
            pass

    def read_all(self):
        liste_fournisseurs = []
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "SELECT * FROM Fournisseurs"
            mon_curseur.execute(chaine_req)
            liste_fournisseurs = mon_curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de la lecture des fournisseurs: {e}")
        finally:
            pass
        return liste_fournisseurs
    
    def update(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "UPDATE Fournisseurs SET nom = ? WHERE id_fournisseur = ?"
            valeurs = (self.nom, self.id_fournisseur)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la mise à jour du fournisseur: {e}")
        finally:
            pass

    def delete(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "DELETE FROM Fournisseurs WHERE id_fournisseur = ?"
            valeurs = (self.id_fournisseur,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la suppression du fournisseur: {e}")
        finally:
            pass