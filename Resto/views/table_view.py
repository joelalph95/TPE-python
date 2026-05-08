from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                                     QTableWidget, QTableWidgetItem, QSpinBox,
                                     QLabel, QMessageBox)
from controllers.table_controller import TableController

class TableView(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.controller = TableController(db)
        self.init_ui()
        self.load_data()
    
    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        form_layout = QHBoxLayout()
        
        self.numero_input = QSpinBox()
        self.numero_input.setRange(1, 100)
        self.numero_input.setPrefix("Table ")
        
        self.capacite_input = QSpinBox()
        self.capacite_input.setRange(1, 20)
        self.capacite_input.setSuffix(" pers.")
        
        add_btn = QPushButton("Ajouter Table")
        add_btn.clicked.connect(self.add_table)
        add_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        form_layout.addWidget(QLabel("Numéro:"))
        form_layout.addWidget(self.numero_input)
        form_layout.addWidget(QLabel("Capacité:"))
        form_layout.addWidget(self.capacite_input)
        form_layout.addWidget(add_btn)
        form_layout.addStretch()
        
        layout.addLayout(form_layout)
        
        btn_layout = QHBoxLayout()
        
        refresh_btn = QPushButton(" Actualiser")
        refresh_btn.clicked.connect(self.load_data)
        
        occuper_btn = QPushButton(" Occuper Table")
        occuper_btn.clicked.connect(self.occuper_table)
        occuper_btn.setStyleSheet("background-color: #e68161; color: white; padding: 8px 15px; border-radius: 5px;")
        
        liberer_btn = QPushButton(" Libérer Table")
        liberer_btn.clicked.connect(self.liberer_table)
        liberer_btn.setStyleSheet("background-color: #218389; color: white; padding: 8px 15px; border-radius: 5px;")
        
        delete_btn = QPushButton(" Supprimer Sélection")
        delete_btn.clicked.connect(self.delete_table)
        delete_btn.setStyleSheet("background-color: #c0152f; color: white; padding: 8px 15px; border-radius: 5px;")
        
        btn_layout.addWidget(refresh_btn)
        btn_layout.addWidget(occuper_btn)
        btn_layout.addWidget(liberer_btn)
        btn_layout.addWidget(delete_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Numéro", "Capacité (pers.)", "État"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
    
    def load_data(self):
        tables = self.controller.get_all_tables()
        self.table.setRowCount(len(tables))
        
        for i, t in enumerate(tables):
            self.table.setItem(i, 0, QTableWidgetItem(str(t.numero)))
            self.table.setItem(i, 1, QTableWidgetItem(str(t.capacite)))
            etat = " Occupée" if t.occupee else " Libre"
            self.table.setItem(i, 2, QTableWidgetItem(etat))
    
    def add_table(self):
        numero = self.numero_input.value()
        capacite = self.capacite_input.value()
        
        if self.controller.add_table(numero, capacite):
            QMessageBox.information(self, "Succès", f"Table {numero} ajoutée")
            self.load_data()
        else:
            QMessageBox.warning(self, "Erreur", "Cette table existe déjà")
    
    def occuper_table(self):
        row = self.table.currentRow()
        if row >= 0:
            numero = int(self.table.item(row, 0).text())
            if self.controller.occuper_table(numero):
                QMessageBox.information(self, "Succès", f"Table {numero} occupée")
                self.load_data()
    
    def liberer_table(self):
        row = self.table.currentRow()
        if row >= 0:
            numero = int(self.table.item(row, 0).text())
            if self.controller.liberer_table(numero):
                QMessageBox.information(self, "Succès", f"Table {numero} libérée")
                self.load_data()
    
    def delete_table(self):
        row = self.table.currentRow()
        if row >= 0:
            numero = int(self.table.item(row, 0).text())
            reply = QMessageBox.question(self, "Confirmation",
                                        f"Supprimer la table {numero} ?",
                                        QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                if self.controller.delete_table(numero):
                    QMessageBox.information(self, "Succès", "Table supprimée")
                    self.load_data()