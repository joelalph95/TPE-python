from views.Fenetre import *
from models.Connexion_base import *

if __name__ == "__main__":
    # Initialiser la base de données
    ConnexionBase.initialize_db()
    
    # Lancer l'application
    f = Fenetre()
    f.mainloop()