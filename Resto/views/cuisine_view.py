from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                                     QTableWidget, QTableWidgetItem, QLabel,
                                     QMessageBox)
from Models.cuisine import Cuisine
from Models.commande import Commande

class CuisineView(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.cuisine = Cuisine(db)
        self.init_ui()
        self.load_data()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        info_layout = QHBoxLayout()
        
        self.info_label = QLabel()
        self.info_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px;")
        
        info_layout.addWidget(self.info_label)
        info_layout.addStretch()
        
        layout.addLayout(info_layout)
        
        btn_layout = QHBoxLayout()
        
        refresh_btn = QPushButton(" Actualiser")
        refresh_btn.clicked.connect(self.load_data)
        
        prete_btn = QPushButton("✓ Marquer Prête")
        prete_btn.clicked.connect(self.marquer_prete)
        prete_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(prete_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Ordre", "Commande ID", "Client", "Nb Plats", "Total (€)"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
    
    def load_data(self):
        file_attente = self.cuisine.get_file_attente()
        self.table.setRowCount(len(file_attente))
        
        taille = len(file_attente)
        self.info_label.setText(f" File d'attente: {taille}/5 commandes")
        
        if taille >= 5:
            self.info_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px; color: #c0152f;")
        else:
            self.info_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px; color: #218389;")
        
        for i, (commande_id, ordre) in enumerate(file_attente):
            commande = Commande.get_by_id(self.db, commande_id)
            if commande:
                self.table.setItem(i, 0, QTableWidgetItem(str(ordre)))
                self.table.setItem(i, 1, QTableWidgetItem(str(commande.id)))
                self.table.setItem(i, 2, QTableWidgetItem(commande.client_nom))
                self.table.setItem(i, 3, QTableWidgetItem(str(len(commande.lignes))))
                self.table.setItem(i, 4, QTableWidgetItem(f"{commande.total_ttc():.2f}"))
    
    def marquer_prete(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une commande")
            return
        
        commande_id = int(self.table.item(row, 1).text())
        
        if self.cuisine.marquer_prete(commande_id):
            QMessageBox.information(self, "Succès", f"Commande #{commande_id} marquée comme prête")
            self.load_data()
        else:
            QMessageBox.warning(self, "Erreur", "Impossible de marquer la commande comme prête")