import sys
import socket
import json
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLineEdit, 
                             QPushButton, QLabel, QMessageBox, QMainWindow)

HOST = '127.0.0.1'
PORT = 65433

class MainWindow(QMainWindow):
    """Это окно, которое открывается ПОСЛЕ входа"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Главное меню")
        self.setFixedSize(300, 200)
        
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Метод Хорд"))
        
        self.a_input = QLineEdit(placeholderText="Число a")
        self.b_input = QLineEdit(placeholderText="Число b")
        layout.addWidget(self.a_input)
        layout.addWidget(self.b_input)
        
        btn = QPushButton("Рассчитать")
        btn.clicked.connect(self.calculate)
        layout.addWidget(btn)
        
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def calculate(self):
        # Отправляем данные на сервер для расчета
        request = {"command": "chord_method", "a": self.a_input.text(), "b": self.b_input.text()}
        # (Тут будет логика отправки на сервер, как в авторизации)
        QMessageBox.information(self, "Результат", "Запрос на расчет отправлен!")

class AuthWindow(QWidget):
    """Окно авторизации (уже знакомое)"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Вход")
        layout = QVBoxLayout()
        
        self.login = QLineEdit(placeholderText="Логин")
        self.password = QLineEdit(placeholderText="Пароль", echoMode=QLineEdit.EchoMode.Password)
        btn = QPushButton("Войти")
        btn.clicked.connect(self.login_action)
        
        layout.addWidget(self.login); layout.addWidget(self.password); layout.addWidget(btn)
        self.setLayout(layout)

    def login_action(self):
        # ... (код отправки на сервер) ...
        # ЕСЛИ УСПЕШНО:
        self.main_window = MainWindow()
        self.main_window.show()
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AuthWindow()
    window.show()
    sys.exit(app.exec())
