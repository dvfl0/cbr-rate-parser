from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,
                             QPushButton, QVBoxLayout, QLineEdit)

class MainWin(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.initUI()

    def initUI(self):
        self.setWindowTitle('imba')
        self.i = 3
        self.main_layout = QVBoxLayout()
        self.main_layout.setAlignment(Qt.AlignCenter)   
        self.main_layout.setSpacing(25)            
        self.main_layout.setContentsMargins(80, 80, 80, 80) 

        self.title = QLabel("ВАШ КАМ ПУХ ТЕР БОЛКИРОВАН")
        self.title.setStyleSheet(
            "color: red; font-size: 64px; font-weight: bold;"
        )
        self.title.setAlignment(Qt.AlignCenter)

        self.warn = QLabel(
            "Не питася зарыть предложение или скачать кампьютер,\n"
            "твоему кампьютеру буде попа"
        )
        self.warn.setStyleSheet("color: black; font-size: 20px;")
        self.warn.setAlignment(Qt.AlignCenter)

        self.attempts = QLabel("У вас всего 3 кампытки")
        self.attempts.setStyleSheet("color: #f76363; font-size: 16px;")
        self.attempts.setAlignment(Qt.AlignCenter)

        self.password = QLineEdit()
        self.password.setPlaceholderText("пароль: ")
        self.password.setFixedWidth(320)
        self.password.setStyleSheet(
            "color: black; font-size: 18px; padding: 8px; "
            "background-color: white; border: 2px solid #f76363;"
        )
        self.password.setAlignment(Qt.AlignCenter)

        self.left = QLabel(f"Осталось: {self.i}")
        self.left.setStyleSheet("color: black; font-size: 16px;")
        self.left.setAlignment(Qt.AlignCenter)

        self.button = QPushButton("ВВОД")
        self.button.setFixedWidth(200)
        self.button.setStyleSheet(
            "background-color: white; color: red; "
            "font-size: 20px; font-weight: bold; "
            "padding: 10px;"
        )

        self.main_layout.addWidget(self.title, alignment=Qt.AlignCenter)
        self.main_layout.addWidget(self.warn, alignment=Qt.AlignCenter)
        self.main_layout.addWidget(self.attempts, alignment=Qt.AlignCenter)
        self.main_layout.addSpacing(20)
        self.main_layout.addWidget(self.password, alignment=Qt.AlignCenter)
        self.main_layout.addWidget(self.left, alignment=Qt.AlignCenter)
        self.main_layout.addSpacing(10)
        self.main_layout.addWidget(self.button, alignment=Qt.AlignCenter)

        self.setLayout(self.main_layout)

        self.setStyleSheet("""
            QWidget {
                background-color: #38afff;
            }
        """)
        self.button.clicked.connect(lambda: self.attemptss())
        self.showFullScreen()

    def attemptss(self):
        self.pas1s = self.password.text()
        if self.pas1s.lower() == "изи":
            self.close()
        else:
            self.i -= 1
            self.left.setText(f"Осталось: {self.i}")
            self.password.clear()

if __name__ == '__main__':
    app = QApplication([])
    window = MainWin()
    app.exec_()