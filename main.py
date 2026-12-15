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
    QVBoxLayout,
    QInputDialog,
    QMessageBox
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
        """Izveido programmas uzdevumu ievades logu."""
    
        # Vidžeti
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Ievadi jaunu uzdevumu...")
        self.add_button = QPushButton("Pievienot")
        self.complete_button = QPushButton("Pabeigt uzdevumu")
        self.edit_button = QPushButton("Rediģēt")
        self.delete_button = QPushButton("Dzēst")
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
        main_layout.addWidget(self.edit_button)
        main_layout.addWidget(self.delete_button)
        
        # Pievieno vidžetus un izkārtojumu galvenajai lapai
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        self.add_button.clicked.connect(self.add_task)
        self.complete_button.clicked.connect(self.complete_task)
        self.edit_button.clicked.connect(self.edit_task)
        self.delete_button.clicked.connect(self.delete_task)

    def add_task(self):
        """Pievieno jaunu uzdevumu uzdevumu sarakstam."""
    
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
        """Atjauno lietotāja saskarni"""
    
        self.task_list.clear()
        for task in self.tasks:
            if task ["done"]:
                prefix = "[x] "
            else:
                prefix = "[ ] "
            display_text = prefix + task["text"]
            self.task_list.addItem(display_text)
    
    def save_tasks(self):
        """Saglabā uzdevumus JSON datnē."""
    
        with open ("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=4)
    
    def load_tasks(self):
        """Ielādē no JSON saglabātos uzdevumus"""
    
        try:
            with open("tasks.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            self.show_corrupted_data_warning()
            return []
        
    def complete_task(self):
        """Maina uzdevuma izpildes statusu uz "Izpildīts". """
    
        row = self.task_list.currentRow()
        if row >= 0:
            self.tasks[row] ["done"] = True
            self.save_tasks()
            self.update_ui()
            
    def edit_task(self):
        """Uzdevumu teksta rediģēšana."""
    
        row = self.task_list.currentRow()
        if row == -1:
            return
        current_text = self.tasks[row]["text"]
        # Atveram dialoglodziņu, kurā jau ierakstīts esošais teksts
        new_text, ok = QInputDialog.getText(
            self,
            "Rediģēt uzdevumu",
            "Uzdevuma teksts:",
            text=current_text
        )
        # Pārbaudām: vai lietotājs nospieda OK un teksts nav tukšs?
        if ok and new_text.strip():
            self.tasks[row]["text"] = new_text.strip()
            self.save_tasks()
            self.update_ui()
            # Atjaunojam iezīmējumu, jo update_ui() sarakstu pārzīmē no jauna
            self.task_list.setCurrentRow(row)
    
    def delete_task(self):
        """Uzdevuma dzēšana ar dzēšanas apstiprināšanu"""
    
        row = self.task_list.currentRow()
        if row == -1:
            return
        # Otrs aizsargnosacījums: vai lietotājs tiešām vēlas dzēst?
        answer = QMessageBox.question(
            self,
            "Dzēst uzdevumu",
            "Vai tiešām dzēst šo uzdevumu?"
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        # Izņemam ierakstu no Python saraksta pēc indeksa
        self.tasks.pop(row)
        # Sinhronizējam ar failu un atjaunojam skatu
        self.save_tasks()
        self.update_ui()
    
    def delete_done_tasks(self):
        """Pēc astlases veic paveikto uzdevumu dzēšanu"""
        row = self.task_list.currentRow()
        if row == -1:
            return
        
        # Paturam tikai tos uzdevumus, kas vēl nav paveikti
        self.tasks = [task for task in self.tasks if not task["done"]]
        answer = QMessageBox.question(
            self,
            "Dzēst uzdevumus",
            "Vai tiešām dzēst šos uzdevumus?"
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        self.tasks.pop(row)
        self.save_tasks()
        self.update_ui()
    
    def show_corrupted_data_warning(self):
        ""'Parāda datu kļūdu paziņojumu.""'
        QMessageBox.warning(
            self,
            "Datu ielādes kļūda",
            "Neizdevās nolasīt failu 'tasks.json', jo dati ir bojāti.\n"
            "Lietotne turpina darbu ar tukšu uzdevumu sarakstu."
        )
    
if __name__ == "__main__":
    #Palaiž lietotni SmartDiary.

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())