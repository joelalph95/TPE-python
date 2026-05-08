from models.Commande_model import *
from datetime import datetime

class Commande_controller:
    def ajouter_commande(cls, id_client, id_livreur=None):
        if not id_client:
            raise ValueError("L'ID client est requis.")
        
        date_commande = datetime.now().strftime("%Y-%m-%d")
        est_livre = 0
        
        commande = Commande_model(0, id_client, date_commande, est_livre, id_livreur)
        return commande.create()

    ajouter_commande = classmethod(ajouter_commande)

    def lister_commandes(cls):
        commande = Commande_model(0, 0, "", 0, 0)
        return commande.read_all()
    
    lister_commandes = classmethod(lister_commandes)

    def modifier_commande(cls, id_commande, id_client, date_commande, est_livre, id_livreur):
        if not id_client or not date_commande:
            raise ValueError("L'ID client et la date sont requis.")
        
        commande = Commande_model(id_commande, id_client, date_commande, est_livre, id_livreur)
        commande.update()

    modifier_commande = classmethod(modifier_commande)

    def livrer_commande(cls, id_commande):
        if not id_commande:
            raise ValueError("L'ID de la commande est requis.")
        commande = Commande_model(id_commande, 0, "", 0, 0)
        commande.livrer_commande()

    livrer_commande = classmethod(livrer_commande)

    def supprimer_commande(cls, id_commande):
        if not id_commande:
            raise ValueError("L'ID de la commande est requis.")
        commande = Commande_model(id_commande, 0, "", 0, 0)
        commande.delete()

    supprimer_commande = classmethod(supprimer_commande)