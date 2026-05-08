class LivreController:  
    def __init__(self, model, viewLivre):  
        self.model = model
        self.view = viewLivre
        

        self.view.btn_add.config(command=self.create)
        self.view.btn_read.config(command=self.read)
        self.view.btn_update.config(command=self.update)
        self.view.btn_delete.config(command=self.delete)


        self.read()

    def create(self):  
        titre_livre, categorie = self.view.get_inputs()
        if titre_livre and categorie:
            self.model.create(titre_livre, categorie)
            self.view.show_message("Succès", f"titre ajouté : {titre_livre}, categorie = {categorie}")
            self.read()
        else:
            self.view.show_warning("Erreur", "Veuillez entrer un titre et un categorie")

    def read(self):
        livres = self.model.read()
        self.view.show_livre(livres)

    def update(self): 
        selected = self.view.get_selected_livre()
        if selected:
            product_id = selected[0] 
            nom, prix = self.view.get_inputs()
            self.model.update(product_id, nom, prix)
            self.view.show_message("Succès", f"livre {product_id} mis à jour")
            self.read()
        else:
            self.view.show_warning("Erreur", "Veuillez sélectionner un livre")

    def delete(self): 
        selected = self.view.get_selected_livre()
        if selected:
            id_livre = selected[0]
            self.model.delete(id_livre)
            self.view.show_message("Succès", f"Livre {id_livre} supprimé")
            self.read()
        else:
            self.view.show_warning("Erreur", "Veuillez sélectionner un Livre")
