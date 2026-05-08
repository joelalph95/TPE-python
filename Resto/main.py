import sys
from PyQt5.QtWidgets import QApplication
from Models.database import Database
from views.main_window import MainWindow
0
def main():
    db = Database("restaurant.db")
    
   
    app = QApplication(sys.argv)
    
    
    app.setStyle('Fusion')
    app.setStyleSheet("""
        QMainWindow {
            background-color: #f8f9fa;
        }
        QPushButton {
            background-color: #218389;
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 5px;
            font-weight: 500;
        }
        QPushButton:hover {
            background-color: #1d7479;
        }
        QPushButton:pressed {
            background-color: #196873;
        }
        QLineEdit, QSpinBox, QDoubleSpinBox, QDateEdit, QComboBox {
            padding: 6px;
            border: 1px solid #ddd;
            border-radius: 4px;
            background-color: white;
        }
        QTableWidget {
            border: 1px solid #ddd;
            border-radius: 5px;
            background-color: white;
        }
        QTableWidget::item:selected {
            background-color: #218389;
            color: white;
        }
        QHeaderView::section {
            background-color: #f0f0f0;
            padding: 8px;
            border: none;
            font-weight: bold;
        }
    """)
    
    window = MainWindow(db)
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()