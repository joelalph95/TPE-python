from models.Livreur_model import *

class Livreur_controller:
    def ajouter_livreur(cls, nom, contact):
        if not nom.strip() or not contact.strip():
            raise ValueError("Le nom et le contact du livreur sont requis.")
        livreur = Livreur_model(0, nom, contact)
        livreur.create()

    ajouter_livreur = classmethod(ajouter_livreur)

    def lister_livreurs(cls):
        livreur = Livreur_model(0, "", "")
        return livreur.read_all()
    
    lister_livreurs = classmethod(lister_livreurs)

    def modifier_livreur(cls, id_livreur, nom, contact):
        if not nom.strip() or not contact.strip():
            raise ValueError("Le nom et le contact du livreur sont requis.")
        livreur = Livreur_model(id_livreur, nom, contact)
        livreur.update()

    modifier_livreur = classmethod(modifier_livreur)

    def supprimer_livreur(cls, id_livreur):
        if not id_livreur:
            raise ValueError("L'ID du livreur est requis.")
        livreur = Livreur_model(id_livreur, "", "")
        livreur.delete()

    supprimer_livreur = classmethod(supprimer_livreur)