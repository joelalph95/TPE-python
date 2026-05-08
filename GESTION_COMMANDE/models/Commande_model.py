from models.Connexion_base import *
from datetime import datetime

class Commande_model:
    def __init__(self, id_commande, id_client, date_commande, est_livre, id_livreur):
        self._id_commande = id_commande
        self._id_client = id_client
        self._date_commande = date_commande
        self._est_livre = est_livre
        self._id_livreur = id_livreur

    def _get_id_commande(self):
        return self._id_commande
    def _set_id_commande(self, id_commande):
        self._id_commande = id_commande

    def _get_id_client(self):
        return self._id_client
    def _set_id_client(self, id_client):
        self._id_client = id_client

    def _get_date_commande(self):
        return self._date_commande
    def _set_date_commande(self, date_commande):
        self._date_commande = date_commande

    def _get_est_livre(self):
        return self._est_livre
    def _set_est_livre(self, est_livre):
        self._est_livre = est_livre

    def _get_id_livreur(self):
        return self._id_livreur
    def _set_id_livreur(self, id_livreur):
        self._id_livreur = id_livreur

    id_commande = property(_get_id_commande, _set_id_commande)
    id_client = property(_get_id_client, _set_id_client)
    date_commande = property(_get_date_commande, _set_date_commande)
    est_livre = property(_get_est_livre, _set_est_livre)
    id_livreur = property(_get_id_livreur, _set_id_livreur)

    def create(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "INSERT INTO Commandes (id_client, date_commande, est_livre, id_livreur) VALUES (?, ?, ?, ?)"
            valeurs = (self.id_client, self.date_commande, self.est_livre, self.id_livreur)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
            return mon_curseur.lastrowid
        except Exception as e:
            print(f"Erreur lors de la création de la commande: {e}")
            return None
        finally:
            pass

    def read_all(self):
        liste_commandes = []
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = """SELECT c.*, l.nom as nom_livreur 
                           FROM Commandes c 
                           LEFT JOIN Livreurs l ON c.id_livreur = l.id_livreur"""
            mon_curseur.execute(chaine_req)
            liste_commandes = mon_curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de la lecture des commandes: {e}")
        finally:
            pass
        return liste_commandes
    
    def update(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "UPDATE Commandes SET id_client = ?, date_commande = ?, est_livre = ?, id_livreur = ? WHERE id_commande = ?"
            valeurs = (self.id_client, self.date_commande, self.est_livre, self.id_livreur, self.id_commande)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la mise à jour de la commande: {e}")
        finally:
            pass

    def delete(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "DELETE FROM Commandes WHERE id_commande = ?"
            valeurs = (self.id_commande,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la suppression de la commande: {e}")
        finally:
            pass

    def livrer_commande(self):
        try:
            ma_connexion = ConnexionBase.get_connexion()
            ConnexionBase.initialize_db()
            mon_curseur = ma_connexion.cursor()
            chaine_req = "UPDATE Commandes SET est_livre = 1 WHERE id_commande = ?"
            valeurs = (self.id_commande,)
            mon_curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de la livraison de la commande: {e}")
        finally:
            pass