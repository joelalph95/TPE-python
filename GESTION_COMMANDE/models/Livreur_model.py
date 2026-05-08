from models.Connexion_base import *

class Livreur_model:
    def __init__(self, id_livreur, nom, contact):
        self._id_livreur = id_livreur
        self._nom = nom
        self._contact = contact

    def _get_id_livreur(self):
        return self._id_livreur
    def _set_id_livreur(self, id_livreur):
        self._id_livreur = id_livreur

    def _get_nom(self):
        return self._nom
    def _set_nom(self, nom):
        self._nom = nom

    def _get_contact(self):
        return self._contact
    def _set_contact(self, contact):
        self._contact = contact

    id_livreur = property(_get_id_livreur, _set_id_livreur)
    nom = property(_get_nom, _set_nom)
    contact = property(_get_contact, _set_contact)

    def create(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "INSERT INTO Livreurs (nom, contact) VALUES (?, ?)"
            valeurs = (self.nom, self.contact)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la création du livreur: {e}")
        finally:
            pass

    def read_all(self):
        liste_livreurs = []
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "SELECT * FROM Livreurs"
            mon_curseur.execute(chaine_req)
            liste_livreurs = mon_curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de la lecture des livreurs: {e}")
        finally:
            pass
        return liste_livreurs
    
    def update(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "UPDATE Livreurs SET nom = ?, contact = ? WHERE id_livreur = ?"
            valeurs = (self.nom, self.contact, self.id_livreur)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la mise à jour du livreur: {e}")
        finally:
            pass

    def delete(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "DELETE FROM Livreurs WHERE id_livreur = ?"
            valeurs = (self.id_livreur,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la suppression du livreur: {e}")
        finally:
            pass