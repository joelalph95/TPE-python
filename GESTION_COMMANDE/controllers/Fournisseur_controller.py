from models.Fournisseur_model import *

class Fournisseur_controller:
    def ajouter_fournisseur(cls, nom):
        if not nom.strip():
            raise ValueError("Le nom du fournisseur est requis.")
        fournisseur = Fournisseur_model(0, nom)
        fournisseur.create()

    ajouter_fournisseur = classmethod(ajouter_fournisseur)

    def lister_fournisseurs(cls):
        fournisseur = Fournisseur_model(0, "")
        return fournisseur.read_all()
    
    lister_fournisseurs = classmethod(lister_fournisseurs)

    def modifier_fournisseur(cls, id_fournisseur, nom):
        if not nom.strip():
            raise ValueError("Le nom du fournisseur est requis.")
        fournisseur = Fournisseur_model(id_fournisseur, nom)
        fournisseur.update()

    modifier_fournisseur = classmethod(modifier_fournisseur)

    def supprimer_fournisseur(cls, id_fournisseur):
        if not id_fournisseur:
            raise ValueError("L'ID du fournisseur est requis.")
        fournisseur = Fournisseur_model(id_fournisseur, "")
        fournisseur.delete()

    supprimer_fournisseur = classmethod(supprimer_fournisseur)