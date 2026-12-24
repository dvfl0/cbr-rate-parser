import sys
import time
import threading
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton,
                             QVBoxLayout, QHBoxLayout, QLabel,
                             QDoubleSpinBox, QComboBox, QSpinBox)
from pynput.mouse import Controller as MouseController, Button
from pynput import keyboard as kb


class AutoClicker(QWidget):
    hotkey_start = pyqtSignal()
    hotkey_stop = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.clicking = False
        self.click_thread = None
        self.listener = None
        self.mouse = MouseController()
        self.current_keys = set()

        self.initUI()
        self.hotkey_start.connect(self.start_clicking)
        self.hotkey_stop.connect(self.stop_clicking)
        self.setup_hotkey()

    def initUI(self):
        self.setWindowTitle("Автокликер")
        self.setFixedSize(300, 250)

        self.label_interval = QLabel("Интервал (секунды):")
        self.interval_spin = QDoubleSpinBox()
        self.interval_spin.setMinimum(0.01)
        self.interval_spin.setMaximum(10)
        self.interval_spin.setSingleStep(0.1)
        self.interval_spin.setValue(0.1)

        self.label_button = QLabel("Кнопка мыши:")
        self.button_combo = QComboBox()
        self.button_combo.addItems(["Левая", "Правая", "Средняя"])

        self.label_clicks = QLabel("Количество кликов (0 = бесконечно):")
        self.clicks_spin = QSpinBox()
        self.clicks_spin.setMinimum(0)
        self.clicks_spin.setMaximum(10000)
        self.clicks_spin.setValue(0)

        self.start_btn = QPushButton("▶ Старт (Ctrl+Shift+S)")
        self.start_btn.clicked.connect(self.start_clicking)
        self.start_btn.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")

        self.stop_btn = QPushButton("■ Стоп (Ctrl+Shift+E)")
        self.stop_btn.clicked.connect(self.stop_clicking)
        self.stop_btn.setEnabled(False)
        self.stop_btn.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")

        self.status_label = QLabel("Статус: Остановлен")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")

        layout = QVBoxLayout()
        layout.addWidget(self.label_interval)
        layout.addWidget(self.interval_spin)
        layout.addWidget(self.label_button)
        layout.addWidget(self.button_combo)
        layout.addWidget(self.label_clicks)
        layout.addWidget(self.clicks_spin)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        layout.addLayout(btn_layout)

        layout.addWidget(self.status_label)
        self.setLayout(layout)

    def setup_hotkey(self):
        def on_press(key):
            self.current_keys.add(key)
            try:
                if (kb.Key.ctrl_l in self.current_keys and
                    kb.Key.shift_l in self.current_keys):
                    if hasattr(key, 'char') and key.char:
                        c = key.char.lower()
                        if c in ('s', 'ы'):
                            self.hotkey_start.emit()
                        elif c in ('e', 'у'):
                            self.hotkey_stop.emit()
            except AttributeError:
                pass

        def on_release(key):
            self.current_keys.discard(key)

        self.listener = kb.Listener(on_press=on_press, on_release=on_release)
        self.listener.daemon = True
        self.listener.start()

    def get_mouse_button(self):
        t = self.button_combo.currentText()
        if t == "Левая":
            return Button.left
        elif t == "Правая":
            return Button.right
        else:
            return Button.middle

    def start_clicking(self):
        if not self.clicking:
            self.clicking = True
            self.start_btn.setEnabled(False)
            self.stop_btn.setEnabled(True)
            self.status_label.setText("Статус: Кликаем...")
            self.status_label.setStyleSheet("color: green; font-weight: bold;")

            self.click_thread = threading.Thread(target=self.click_loop)
            self.click_thread.daemon = True
            self.click_thread.start()

    def stop_clicking(self):
        self.clicking = False
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.status_label.setText("Статус: Остановлен")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")

    def click_loop(self):
        interval = self.interval_spin.value()
        button = self.get_mouse_button()
        max_clicks = self.clicks_spin.value()
        clicks_done = 0

        while self.clicking:
            self.mouse.click(button)
            clicks_done += 1

            if max_clicks > 0 and clicks_done >= max_clicks:
                self.stop_clicking()
                break

            time.sleep(interval)

    def closeEvent(self, event):
        self.stop_clicking()
        if self.listener:
            self.listener.stop()
        event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = AutoClicker()
    window.show()
    sys.exit(app.exec_())