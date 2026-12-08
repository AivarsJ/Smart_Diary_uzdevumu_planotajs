import sys
import json
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLineEdit,
    QPushButton,
    QListWidget,
    QHBoxLayout,
    QVBoxLayout
)

class MainWindow(QMainWindow):
    def __init__(self):
        # Izveido galveno logu
        super().__init__()
        self.setWindowTitle("PC1 — Uzdevumu pārvaldnieks")
        self.setGeometry(100, 100, 400, 200)
        
        # Ielādē saglabātos datus
        self.tasks = self.load_tasks()
        
        # Izveido lietotāja saskarni
        self.input_window()
        
        # Attēlo ielādētos uzdevumus
        self.update_ui()

    def input_window(self):
        # Vidžeti
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Ievadi jaunu uzdevumu...")
        self.add_button = QPushButton("Pievienot")
        self.complete_button = QPushButton("Pabeigt uzdevumu")
        self.task_list = QListWidget()
        
        # Horizontālais izkārtojums
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)
                
        # Vertikālais izkārtojums
        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addWidget(self.complete_button)
        
        # Pievieno vidžetus un izkārtojumu galvenajai lapai
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        self.add_button.clicked.connect(self.add_task)
        self.complete_button.clicked.connect(self.complete_task)

    def add_task(self):
        # 1. Nolasām tekstu un noņemam tukšās atstarpes sākumā un beigās
        task_text = self.task_input.text().strip()
        
        # 2. Ievades pārbaude
        if not task_text:
            return # Ja teksts ir tukšs, pārtraucam izpildi
        
        # 3. Izveidojam uzdevuma vārdnīcu
        task = {"text": task_text, "done": False}
        
        # 4. Pievienojam uzdevumu Python sarakstam
        self.tasks.append(task)  

        # 5. Atjauno lietotāja saskarni
        self.update_ui()
        
        # 6. Saglabā datus JSON datnē
        self.save_tasks()

        # 7. Attīram ievades lauku nākamajam uzdevumam
        self.task_input.clear()
    
    def update_ui(self):
        self.task_list.clear()
        for task in self.tasks:
            if task ["done"]:
                prefix = "[x] "
            else:
                prefix = "[ ] "
            display_text = prefix + task["text"]
            self.task_list.addItem(display_text)
    
    def save_tasks(self):
        with open ("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=4)
    
    def load_tasks(self):
        try:
            with open("tasks.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    
    def complete_task(self):
        row = self.task_list.currentRow()
        if row >= 0:
            self.tasks[row] ["done"] = True
            self.save_tasks()
            self.update_ui()
            
            
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())