from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                                     QTableWidget, QTableWidgetItem, QLineEdit, 
                                     QLabel, QDateEdit, QMessageBox, QDoubleSpinBox)
from PyQt5.QtCore import QDate
from controllers.ingredient_controller import IngredientController

class IngredientView(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.controller = IngredientController(db)
        self.init_ui()
        self.load_data()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Formulaire d'ajout
        form_layout = QHBoxLayout()
        
        self.nom_input = QLineEdit()
        self.nom_input.setPlaceholderText("Nom de l'ingrédient")
        
        self.stock_input = QDoubleSpinBox()
        self.stock_input.setRange(0, 10000)
        self.stock_input.setSuffix(" kg")
        self.stock_input.setDecimals(2)
        
        self.seuil_input = QDoubleSpinBox()
        self.seuil_input.setRange(0, 1000)
        self.seuil_input.setSuffix(" kg")
        self.seuil_input.setDecimals(2)
        
        self.peremption_input = QDateEdit()
        self.peremption_input.setDate(QDate.currentDate().addDays(30))
        self.peremption_input.setCalendarPopup(True)
        
        self.prix_input = QDoubleSpinBox()
        self.prix_input.setRange(0, 1000)
        self.prix_input.setSuffix(" €/kg")
        self.prix_input.setDecimals(2)
        
        add_btn = QPushButton("Ajouter Ingrédient")
        add_btn.clicked.connect(self.add_ingredient)
        add_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        form_layout.addWidget(QLabel("Nom:"))
        form_layout.addWidget(self.nom_input)
        form_layout.addWidget(QLabel("Stock:"))
        form_layout.addWidget(self.stock_input)
        form_layout.addWidget(QLabel("Seuil:"))
        form_layout.addWidget(self.seuil_input)
        form_layout.addWidget(QLabel("Péremption:"))
        form_layout.addWidget(self.peremption_input)
        form_layout.addWidget(QLabel("Prix:"))
        form_layout.addWidget(self.prix_input)
        form_layout.addWidget(add_btn)
        
        layout.addLayout(form_layout)
        
        # Boutons d'action
        btn_layout = QHBoxLayout()
        
        refresh_btn = QPushButton(" Actualiser")
        refresh_btn.clicked.connect(self.load_data)
        
        alertes_btn = QPushButton(" Voir Alertes Stock")
        alertes_btn.clicked.connect(self.show_alertes)
        alertes_btn.setStyleSheet("background-color: #e68161; color: white; padding: 8px 15px; border-radius: 5px;")
        
        delete_btn = QPushButton(" Supprimer Sélection")
        delete_btn.clicked.connect(self.delete_ingredient)
        delete_btn.setStyleSheet("background-color: #c0152f; color: white; padding: 8px 15px; border-radius: 5px;")
        
        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(alertes_btn)
        btn_layout.addWidget(delete_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Nom", "Stock (kg)", "Seuil (kg)", "Péremption", "Prix/kg (€)", "État"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
    
    def load_data(self):
        ingredients = self.controller.get_all_ingredients()
        self.table.setRowCount(len(ingredients))
        
        for i, ing in enumerate(ingredients):
            self.table.setItem(i, 0, QTableWidgetItem(ing.nom))
            self.table.setItem(i, 1, QTableWidgetItem(f"{ing.stock_kg:.2f}"))
            self.table.setItem(i, 2, QTableWidgetItem(f"{ing.seuil_reappro:.2f}"))
            self.table.setItem(i, 3, QTableWidgetItem(ing.peremption.strftime("%Y-%m-%d")))
            self.table.setItem(i, 4, QTableWidgetItem(f"{ing.prix_kg:.2f}"))
            
            # État
            etat = " OK"
            if ing.est_perime():
                etat = " PÉRIMÉ"
            elif ing.alerte_stock():
                etat = " STOCK BAS"
            self.table.setItem(i, 5, QTableWidgetItem(etat))
    
    def add_ingredient(self):
        nom = self.nom_input.text().strip()
        if not nom:
            QMessageBox.warning(self, "Erreur", "Le nom est obligatoire")
            return
        
        stock = self.stock_input.value()
        seuil = self.seuil_input.value()
        peremption = self.peremption_input.date().toString("yyyy-MM-dd")
        prix = self.prix_input.value()
        
        if self.controller.add_ingredient(nom, stock, seuil, peremption, prix):
            QMessageBox.information(self, "Succès", f"Ingrédient '{nom}' ajouté")
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.warning(self, "Erreur", "Impossible d'ajouter l'ingrédient")
    
    def delete_ingredient(self):
        row = self.table.currentRow()
        if row >= 0:
            nom = self.table.item(row, 0).text()
            reply = QMessageBox.question(self, "Confirmation", 
                                        f"Supprimer l'ingrédient '{nom}' ?",
                                        QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                if self.controller.delete_ingredient(nom):
                    QMessageBox.information(self, "Succès", "Ingrédient supprimé")
                    self.load_data()
    
    def show_alertes(self):
        alertes = self.controller.get_alertes_stock()
        if alertes:
            msg = " Ingrédients en alerte:\n\n"
            for ing in alertes:
                msg += f"• {ing.nom}: {ing.stock_kg:.2f} kg (seuil: {ing.seuil_reappro:.2f} kg)\n"
            QMessageBox.warning(self, "Alertes Stock", msg)
        else:
            QMessageBox.information(self, "Stock OK", "Aucune alerte de stock")
    
    def clear_form(self):
        self.nom_input.clear()
        self.stock_input.setValue(0)
        self.seuil_input.setValue(0)
        self.peremption_input.setDate(QDate.currentDate().addDays(30))
        self.prix_input.setValue(0)