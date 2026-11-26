import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PC1 — Uzdevumu pārvaldnieks")
        self.setGeometry(100, 100, 400, 200)

        label = QLabel("Hello, PC1!", self)
        label.setStyleSheet("font-size: 18px; qproperty-alignment: AlignCenter;")
        self.setCentralWidget(label)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())