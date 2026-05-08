from models.Produit_model import *

class Produit_controller:
    def ajouter_produit(cls, nom, prix, stock, id_fournisseur):
        if not nom.strip():
            raise ValueError("Le nom du produit est requis.")
        try:
            prix = float(prix)
            stock = int(stock)
        except ValueError:
            raise ValueError("Le prix doit être un nombre et le stock un entier.")
        
        if prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        if stock < 0:
            raise ValueError("Le stock ne peut pas être négatif.")

        produit = Produit_model(0, nom, prix, stock, id_fournisseur)
        produit.create()

    ajouter_produit = classmethod(ajouter_produit)

    def lister_produits(cls):
        produit = Produit_model(0, "", 0, 0, 0)
        return produit.read_all()
    
    lister_produits = classmethod(lister_produits)

    def modifier_produit(cls, id_produit, nom, prix, stock, id_fournisseur):
        if not nom.strip():
            raise ValueError("Le nom du produit est requis.")
        try:
            prix = float(prix)
            stock = int(stock)
        except ValueError:
            raise ValueError("Le prix doit être un nombre et le stock un entier.")
        
        if prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        if stock < 0:
            raise ValueError("Le stock ne peut pas être négatif.")

        produit = Produit_model(id_produit, nom, prix, stock, id_fournisseur)
        produit.update()

    modifier_produit = classmethod(modifier_produit)

    def supprimer_produit(cls, id_produit):
        if not id_produit:
            raise ValueError("L'ID du produit est requis.")
        produit = Produit_model(id_produit, "", 0, 0, 0)
        produit.delete()

    supprimer_produit = classmethod(supprimer_produit)