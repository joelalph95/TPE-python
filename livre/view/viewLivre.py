import tkinter as tk           
from tkinter import messagebox    

class LivreView:  
    def __init__(self, root):     
        self.root = root

        tk.Label(root, text="Titre du livre ").grid(row=0, column=0)  
        self.entry_titre = tk.Entry(root)                             
        self.entry_titre.grid(row=0, column=1)

        tk.Label(root, text="Categorie ").grid(row=1, column=0)  
        self.entry_categorie = tk.Entry(root)                              
        self.entry_categorie.grid(row=1, column=1)

        self.btn_add = tk.Button(root, text="Ajouter")
        self.btn_add.grid(row=2, column=0)

        self.btn_read = tk.Button(root, text="Lire")
        self.btn_read.grid(row=2, column=1)

        self.btn_update = tk.Button(root, text="Modifier")
        self.btn_update.grid(row=3, column=0)

        self.btn_delete = tk.Button(root, text="Supprimer")
        self.btn_delete.grid(row=3, column=1)

        self.listbox = tk.Listbox(root, width=50)
        self.listbox.grid(row=4, column=0, columnspan=2)

    def get_inputs(self): 
        return self.entry_titre.get(), self.entry_categorie.get()

    def show_livre(self, livres):  
        self.listbox.delete(0, tk.END)  
        for p in livres:
            self.listbox.insert(tk.END, p)

    def get_selected_livre(self):  
        try:
            return self.listbox.get(self.listbox.curselection())
        except:
            return None

    def show_message(self, titre, message):  
        messagebox.showinfo(titre, message)

    def show_warning(self, titre, message):  
        messagebox.showwarning(titre, message)
