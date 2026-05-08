from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                                     QTableWidget, QTableWidgetItem, QLineEdit,
                                     QLabel, QMessageBox, QDoubleSpinBox, QComboBox,
                                     QDialog, QFormLayout, QDialogButtonBox)
from controllers.menu_controller import MenuController

class MenuView(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.controller = MenuController(db)
        self.init_ui()
        self.load_data()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        form_layout = QHBoxLayout()
        
        self.nom_input = QLineEdit()
        self.nom_input.setPlaceholderText("Nom du plat")
        
        self.prix_input = QDoubleSpinBox()
        self.prix_input.setRange(0, 500)
        self.prix_input.setSuffix(" €")
        self.prix_input.setDecimals(2)
        
        self.categorie_input = QComboBox()
        self.categorie_input.addItems(["Entrée", "Plat principal", "Dessert", "Boisson"])
        
        add_btn = QPushButton("Ajouter Plat")
        add_btn.clicked.connect(self.add_menu_item)
        add_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        form_layout.addWidget(QLabel("Nom:"))
        form_layout.addWidget(self.nom_input)
        form_layout.addWidget(QLabel("Prix HT:"))
        form_layout.addWidget(self.prix_input)
        form_layout.addWidget(QLabel("Catégorie:"))
        form_layout.addWidget(self.categorie_input)
        form_layout.addWidget(add_btn)
        
        layout.addLayout(form_layout)
        
        btn_layout = QHBoxLayout()
        
        refresh_btn = QPushButton(" Actualiser")
        refresh_btn.clicked.connect(self.load_data)
        
        recette_btn = QPushButton(" Définir Recette")
        recette_btn.clicked.connect(self.define_recette)
        recette_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        delete_btn = QPushButton(" Supprimer Sélection")
        delete_btn.clicked.connect(self.delete_menu_item)
        delete_btn.setStyleSheet("background-color: #c0152f; color: white; padding: 8px 15px; border-radius: 5px;")
        
        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(recette_btn)
        btn_layout.addWidget(delete_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nom", "Prix HT (€)", "Catégorie", "Disponible"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
    
    def load_data(self):
        menu_items = self.controller.get_all_menu_items()
        self.table.setRowCount(len(menu_items))
        
        for i, item in enumerate(menu_items):
            self.table.setItem(i, 0, QTableWidgetItem(str(item.id)))
            self.table.setItem(i, 1, QTableWidgetItem(item.nom))
            self.table.setItem(i, 2, QTableWidgetItem(f"{item.prix_ht:.2f}"))
            self.table.setItem(i, 3, QTableWidgetItem(item.categorie))
            self.table.setItem(i, 4, QTableWidgetItem("✓ Oui" if item.disponible else "✗ Non"))
    
    def add_menu_item(self):
        nom = self.nom_input.text().strip()
        if not nom:
            QMessageBox.warning(self, "Erreur", "Le nom est obligatoire")
            return
        
        prix_ht = self.prix_input.value()
        categorie = self.categorie_input.currentText()
        
        if self.controller.add_menu_item(nom, prix_ht, categorie, {}):
            QMessageBox.information(self, "Succès", f"Plat '{nom}' ajouté. Définissez sa recette maintenant.")
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.warning(self, "Erreur", "Impossible d'ajouter le plat")
    
    def define_recette(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Erreur", "Sélectionnez un plat")
            return
        
        menu_item_id = int(self.table.item(row, 0).text())
        QMessageBox.information(self, "Info", "Fonctionnalité de recette à implémenter via dialogue")
    
    def delete_menu_item(self):
        row = self.table.currentRow()
        if row >= 0:
            menu_item_id = int(self.table.item(row, 0).text())
            nom = self.table.item(row, 1).text()
            reply = QMessageBox.question(self, "Confirmation",
                                        f"Supprimer le plat '{nom}' ?",
                                        QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                if self.controller.delete_menu_item(menu_item_id):
                    QMessageBox.information(self, "Succès", "Plat supprimé")
                    self.load_data()
    
    def clear_form(self):
        self.nom_input.clear()
        self.prix_input.setValue(0)
        self.categorie_input.setCurrentIndex(0)