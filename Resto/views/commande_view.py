from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                                     QTableWidget, QTableWidgetItem, QLineEdit,
                                     QLabel, QMessageBox, QSpinBox, QComboBox)
from controllers.commande_controller import CommandeController
from controllers.menu_controller import MenuController
from controllers.table_controller import TableController
from Models.cuisine import Cuisine

class CommandeView(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.controller = CommandeController(db)
        self.menu_controller = MenuController(db)
        self.table_controller = TableController(db)
        self.cuisine = Cuisine(db)
        self.current_commande_id = None
        self.init_ui()
        self.load_data()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        form_layout = QHBoxLayout()
        
        self.client_input = QLineEdit()
        self.client_input.setPlaceholderText("Nom du client")
        
        self.table_combo = QComboBox()
        self.refresh_tables()
        
        create_btn = QPushButton("Nouvelle Commande")
        create_btn.clicked.connect(self.create_commande)
        create_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        form_layout.addWidget(QLabel("Client:"))
        form_layout.addWidget(self.client_input)
        form_layout.addWidget(QLabel("Table:"))
        form_layout.addWidget(self.table_combo)
        form_layout.addWidget(create_btn)
        
        layout.addLayout(form_layout)
        
        plat_layout = QHBoxLayout()
        
        self.commande_combo = QComboBox()
        
        self.menu_combo = QComboBox()
        self.refresh_menu()
        
        self.quantite_input = QSpinBox()
        self.quantite_input.setRange(1, 20)
        self.quantite_input.setValue(1)
        
        add_plat_btn = QPushButton("Ajouter Plat")
        add_plat_btn.clicked.connect(self.add_plat)
        add_plat_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        plat_layout.addWidget(QLabel("Commande:"))
        plat_layout.addWidget(self.commande_combo)
        plat_layout.addWidget(QLabel("Plat:"))
        plat_layout.addWidget(self.menu_combo)
        plat_layout.addWidget(QLabel("Qté:"))
        plat_layout.addWidget(self.quantite_input)
        plat_layout.addWidget(add_plat_btn)
        
        layout.addLayout(plat_layout)
        
        btn_layout = QHBoxLayout()
        
        refresh_btn = QPushButton(" Actualiser")
        refresh_btn.clicked.connect(self.load_data)
        
        cuisine_btn = QPushButton(" Envoyer Cuisine")
        cuisine_btn.clicked.connect(self.send_to_cuisine)
        cuisine_btn.setStyleSheet("background-color: #e68161; color: white; padding: 8px 15px; border-radius: 5px;")
        
        payer_btn = QPushButton(" Payer")
        payer_btn.clicked.connect(self.payer_commande)
        payer_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(cuisine_btn)
        btn_layout.addWidget(payer_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Client", "Date", "Table", "État", "Total TTC (€)"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
    
    def refresh_tables(self):
        self.table_combo.clear()
        tables = self.table_controller.get_all_tables()
        for t in tables:
            if not t.occupee:
                self.table_combo.addItem(f"Table {t.numero}", t.numero)
    
    def refresh_menu(self):
        self.menu_combo.clear()
        menu_items = self.menu_controller.get_all_menu_items()
        for item in menu_items:
            if item.disponible:
                self.menu_combo.addItem(item.nom, item.id)
    
    def load_data(self):
        commandes = self.controller.get_all_commandes()
        self.table.setRowCount(len(commandes))
        
        self.commande_combo.clear()
        
        for i, cmd in enumerate(commandes):
            self.table.setItem(i, 0, QTableWidgetItem(str(cmd.id)))
            self.table.setItem(i, 1, QTableWidgetItem(cmd.client_nom))
            self.table.setItem(i, 2, QTableWidgetItem(cmd.date.strftime("%Y-%m-%d %H:%M")))
            self.table.setItem(i, 3, QTableWidgetItem(str(cmd.table_numero) if cmd.table_numero else "N/A"))
            self.table.setItem(i, 4, QTableWidgetItem(cmd.etat))
            self.table.setItem(i, 5, QTableWidgetItem(f"{cmd.total_ttc():.2f}"))
            
            if cmd.etat == "en cours":
                self.commande_combo.addItem(f"Cmd #{cmd.id} - {cmd.client_nom}", cmd.id)
    
    def create_commande(self):
        client = self.client_input.text().strip()
        if not client:
            QMessageBox.warning(self, "Erreur", "Le nom du client est obligatoire")
            return
        
        table_numero = self.table_combo.currentData()
        commande = self.controller.create_commande(client, table_numero)
        
        if commande:
            QMessageBox.information(self, "Succès", f"Commande #{commande.id} créée")
            self.load_data()
            self.refresh_tables()
            self.client_input.clear()
        else:
            QMessageBox.warning(self, "Erreur", "Impossible de créer la commande")
    
    def add_plat(self):
        commande_id = self.commande_combo.currentData()
        if not commande_id:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une commande")
            return
        
        menu_item_id = self.menu_combo.currentData()
        quantite = self.quantite_input.value()
        
        success, msg = self.controller.add_plat_to_commande(commande_id, menu_item_id, quantite)
        
        if success:
            QMessageBox.information(self, "Succès", msg)
            self.load_data()
        else:
            QMessageBox.warning(self, "Erreur", msg)
    
    def send_to_cuisine(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une commande")
            return
        
        commande_id = int(self.table.item(row, 0).text())
        
        if self.controller.envoyer_cuisine(commande_id, self.cuisine):
            QMessageBox.information(self, "Succès", "Commande envoyée en cuisine")
            self.load_data()
        else:
            QMessageBox.warning(self, "Erreur", "Impossible d'envoyer en cuisine (file pleine ou stock insuffisant)")
    
    def payer_commande(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une commande")
            return
        
        commande_id = int(self.table.item(row, 0).text())
        
        if self.controller.payer_commande(commande_id):
            QMessageBox.information(self, "Succès", "Commande payée et table libérée")
            self.load_data()
            self.refresh_tables()
        else:
            QMessageBox.warning(self, "Erreur", "La commande doit être prête pour être payée")