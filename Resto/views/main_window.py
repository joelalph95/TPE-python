from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QTabWidget, 
                                     QPushButton, QLabel, QStatusBar)
from PyQt5.QtCore import Qt
from views.ingredient_view import IngredientView
from views.menu_view import MenuView
from views.table_view import TableView
from views.commande_view import CommandeView
from views.cuisine_view import CuisineView

class MainWindow(QMainWindow):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("🍽️ Système de Gestion de Restaurant")
        self.setGeometry(100, 100, 1200, 800)
        
       
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        
        title = QLabel("Système de Gestion de Restaurant")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #218389; padding: 15px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
       
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #ddd;
                border-radius: 5px;
                background: white;
            }
            QTabBar::tab {
                background: #f0f0f0;
                padding: 10px 20px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
            }
            QTabBar::tab:selected {
                background: #218389;
                color: white;
            }
        """)
        
        
        self.ingredient_view = IngredientView(self.db)
        self.menu_view = MenuView(self.db)
        self.table_view = TableView(self.db)
        self.commande_view = CommandeView(self.db)
        self.cuisine_view = CuisineView(self.db)
        
        self.tabs.addTab(self.ingredient_view, "📦 Ingrédients")
        self.tabs.addTab(self.menu_view, "📋 Menu")
        self.tabs.addTab(self.table_view, "🪑 Tables")
        self.tabs.addTab(self.commande_view, "🧾 Commandes")
        self.tabs.addTab(self.cuisine_view, "👨‍🍳 Cuisine")
        
        layout.addWidget(self.tabs)
        
       
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Prêt")