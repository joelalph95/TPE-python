class MembreController:  
    def __init__(self, model, viewMembre):
        self.model = model 
        self.viewMembre = viewMembre
        self.viewMembre.btn_ajouter.config(command=self.ajouterMembre)
        self.viewMembre.btn_efface.config(command=self.efface)
        
        self.afficheMembre()
        
    def ajouterMembre(self) :
        nom, contact = self.viewMembre.get_inputs()
        if nom and contact:
            self.model.ajouterMembre(nom, contact)
            self.viewMembre.show_message("Succès", f"nom ajouté : {nom}, contact = {contact}")
            self.afficheMembre()
        else:
            self.viewMembre.show_warning("Erreur", "Veuillez entrer un nom et un contact")
            
    def afficheMembre(self) :
        membres = self.model.afficheMembre()
        self.viewMembre.show_membre(membres)  
        
    def efface(self): 
        selected = self.viewMembre.get_selected_membre()
        if selected:
            id_membre = selected[0]
            self.model.efface(id_membre)
            self.viewMembre.show_message("Succès", f"membre {id_membre} supprimé")
            self.afficheMembre()
        else:
            self.viewMembre.show_warning("Erreur", "Veuillez sélectionner un membre") 