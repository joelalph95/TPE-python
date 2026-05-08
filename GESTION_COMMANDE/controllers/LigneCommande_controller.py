from models.LigneCommande_model import *

class LigneCommande_controller:
    def ajouter_ligne_commande(cls, id_produit, id_commande, quantite):
        if not id_produit or not id_commande or not quantite:
            raise ValueError("Le produit, la commande et la quantité sont requis.")
        
        try:
            quantite = int(quantite)
        except ValueError:
            raise ValueError("La quantité doit être un entier.")
        
        if quantite <= 0:
            raise ValueError("La quantité doit être positive.")

        ligne = LigneCommande_model(0, id_produit, id_commande, quantite)
        ligne.create()

    ajouter_ligne_commande = classmethod(ajouter_ligne_commande)

    def lister_lignes_commande(cls):
        ligne = LigneCommande_model(0, 0, 0, 0)
        return ligne.read_all()
    
    lister_lignes_commande = classmethod(lister_lignes_commande)

    def lister_lignes_par_commande(cls, id_commande):
        ligne = LigneCommande_model(0, 0, 0, 0)
        return ligne.read_by_commande(id_commande)

    lister_lignes_par_commande = classmethod(lister_lignes_par_commande)

    def modifier_ligne_commande(cls, id_ligne, id_produit, id_commande, quantite):
        if not id_produit or not id_commande or not quantite:
            raise ValueError("Le produit, la commande et la quantité sont requis.")
        
        try:
            quantite = int(quantite)
        except ValueError:
            raise ValueError("La quantité doit être un entier.")
        
        if quantite <= 0:
            raise ValueError("La quantité doit être positive.")

        ligne = LigneCommande_model(id_ligne, id_produit, id_commande, quantite)
        ligne.update()

    modifier_ligne_commande = classmethod(modifier_ligne_commande)

    def supprimer_ligne_commande(cls, id_ligne):
        if not id_ligne:
            raise ValueError("L'ID de la ligne de commande est requis.")
        ligne = LigneCommande_model(id_ligne, 0, 0, 0)
        ligne.delete()

    supprimer_ligne_commande = classmethod(supprimer_ligne_commande)