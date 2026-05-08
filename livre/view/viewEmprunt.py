import tkinter as tk           
from tkinter import messagebox    

class EmpruntView:  
    def __init__(self, root):     
        self.root = root
        
        tk.Label(root, text="date emprunt ").grid(row=0, column=0)  
        self.entry_date = tk.Entry(root)                             
        self.entry_date.grid(row=0, column=1)

        tk.Label(root, text="Numero livre ").grid(row=1, column=0)  
        self.entry_numerol = tk.Entry(root)                              
        self.entry_numerol.grid(row=1, column=1)
        
        tk.Label(root, text="Numero membre ").grid(row=2, column=0)  
        self.entry_numerom = tk.Entry(root)                              
        self.entry_numerom.grid(row=2, column=1)

        self.btn_ajouter = tk.Button(root, text="Ajouter")
        self.btn_ajouter.grid(row=3, column=0)
        
        self.btn_efface = tk.Button(root, text="Supprimer")
        self.btn_efface.grid(row=3, column=1)
        
        self.listbox = tk.Listbox(root, width=50)
        self.listbox.grid(row=4, column=0, columnspan=2)
        
    def get_inputs(self): 
        return self.entry_date.get(), self.entry_numerol.get(), self.entry_numerom.get()

    def show_emprunt(self, emprunt):  
        self.listbox.delete(0, tk.END)  
        for p in emprunt:
            self.listbox.insert(tk.END, p)

    def get_selected_emprunt(self):  
        try:
            return self.listbox.get(self.listbox.curselection())
        except:
            return None

    def show_message(self, id_livre, message):  
        messagebox.showinfo(id_livre, message)

    def show_warning(self, id_livre, message):  
        messagebox.showwarning(id_livre, message)