import tkinter as tk           
from tkinter import messagebox    

class MembreView:  
    def __init__(self, root):     
        self.root = root
        
        tk.Label(root, text="Nom Membre ").grid(row=0, column=0)  
        self.entry_nom = tk.Entry(root)                             
        self.entry_nom.grid(row=0, column=1)

        tk.Label(root, text="Contact Membre ").grid(row=1, column=0)  
        self.entry_contact = tk.Entry(root)                              
        self.entry_contact.grid(row=1, column=1)

        self.btn_ajouter = tk.Button(root, text="Ajouter")
        self.btn_ajouter.grid(row=2, column=0)
        
        self.listbox = tk.Listbox(root, width=50)
        self.listbox.grid(row=3, column=0, columnspan=2)
        
        self.btn_efface = tk.Button(root, text="Supprimer")
        self.btn_efface.grid(row=2, column=1)

    def get_inputs(self): 
        return self.entry_nom.get(), self.entry_contact.get()

    def show_membre(self, membres):  
        self.listbox.delete(0, tk.END)  
        for p in membres:
            self.listbox.insert(tk.END, p)

    def get_selected_membre(self):  
        try:
            return self.listbox.get(self.listbox.curselection())
        except:
            return None

    def show_message(self, nom, message):  
        messagebox.showinfo(nom, message)

    def show_warning(self, nom, message):  
        messagebox.showwarning(nom, message)
