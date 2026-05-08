class EmpruntController:  
    def __init__(self, model, viewEmprunt):
        self.model = model 
        self.viewEmprunt = viewEmprunt
        self.viewEmprunt.btn_ajouter.config(command=self.emprunter)
        self.viewEmprunt.btn_efface.config(command=self.effaceM)
        
        self.regarder()
        
    def emprunter(self) :
        date, id_livre, id_membre = self.viewEmprunt.get_inputs()
        if date and id_livre and id_membre:
            self.model.emprunter(date, id_livre, id_membre)
            self.viewEmprunt.show_message("Succès", f"date ajouté : {date}, numero livre = {id_livre}, numero membre = {id_membre}")
            self.regarder()
        else:
            self.viewEmprunt.show_warning("Erreur", "Veuillez entrer un date et un numero livre et un numero membre")
            
    def regarder(self) :
        emprunt = self.model.regarder()
        self.viewEmprunt.show_emprunt(emprunt)
        
    def effaceM(self): 
        selected = self.viewEmprunt.get_selected_emprunt()
        if selected:
            id_emprunt = selected[0]
            self.model.effaceM(id_emprunt)
            self.viewEmprunt.show_message("Succès", f"emprunt {id_emprunt} supprimé")
            self.regarder()
        else:
            self.viewEmprunt.show_warning("Erreur", "Veuillez sélectionner un emprunt") 
    