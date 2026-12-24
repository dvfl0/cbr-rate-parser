from PyQt5.QtCore import Qt, QPropertyAnimation, QTimer, QRect, QEasingCurve, QDateTime
from PyQt5.QtGui import QPainter, QPainterPath, QLinearGradient, QColor, QPen
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QInputDialog
import requests
from datetime import datetime

def get_weather(city):
    url = f"https://wttr.in/{city}?format=%C+%t+%w"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return response.text.strip()
        return None
    except requests.exceptions.RequestException:
        return None

def get_weather_icon(weather_text):
    weather_lower = weather_text.lower()
    if "sun" in weather_lower or "clear" in weather_lower:
        return "☀️"
    elif "cloud" in weather_lower or "overcast" in weather_lower:
        return "☁️"
    elif "rain" in weather_lower or "drizzle" in weather_lower:
        return "🌧️"
    elif "snow" in weather_lower:
        return "❄️"
    elif "thunder" in weather_lower or "storm" in weather_lower:
        return "⛈️"
    elif "fog" in weather_lower or "mist" in weather_lower:
        return "🌫️"
    else:
        return "🌡️"

class main_win(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.drag_position = None

        self.gradient_offset = 0
        self.current_city = "Пермь"
        
        self.initUI()
        self.update_weather()
        
        self.gradient_timer = QTimer()
        self.gradient_timer.timeout.connect(self.animate_gradient)
        self.gradient_timer.start(50)
        
        self.weather_timer = QTimer()
        self.weather_timer.timeout.connect(self.update_weather)
        self.weather_timer.start(1800000)
        
        QTimer.singleShot(100, self.show_animation)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        path = QPainterPath()
        radius = 20
        path.addRoundedRect(0, 0, self.width(), self.height(), radius, radius)
        
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        
        # Двигаем точки цвета в диапазоне [0, 1]
        offset = self.gradient_offset
        
        # Точка 1: от 0.0 до 0.4
        pos1 = 0.0 + offset * 0.4
        # Точка 2: от 0.3 до 0.7
        pos2 = 0.3 + offset * 0.4
        # Точка 3: от 0.6 до 1.0
        pos3 = 0.6 + offset * 0.4
        
        # Ограничиваем, чтобы не выходили за [0, 1]
        pos1 = min(1.0, pos1)
        pos2 = min(1.0, pos2)
        pos3 = min(1.0, pos3)
        
        gradient.setColorAt(0.0, QColor(12, 20, 6))
        gradient.setColorAt(pos1, QColor(23, 56, 2))
        gradient.setColorAt(pos2, QColor(12, 20, 6))
        gradient.setColorAt(pos3, QColor(23, 56, 2))
        gradient.setColorAt(1.0, QColor(12, 20, 6))
        
        painter.fillPath(path, gradient)
        
        pen = QPen(QColor(255, 255, 255, 30))
        pen.setWidth(1)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRoundedRect(1, 1, self.width()-2, self.height()-2, radius, radius)

    def animate_gradient(self):
        self.gradient_offset += 0.006
        
        if self.gradient_offset > 1.0:
            self.gradient_offset = 0.006
        self.update()

    def show_animation(self):
        self.anim = QPropertyAnimation(self, b"geometry")
        self.anim.setDuration(400)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)
        end_rect = self.geometry()
        start_rect = QRect(
            end_rect.x() + end_rect.width() // 4,
            end_rect.y() - 50,
            end_rect.width() // 2,
            end_rect.height() // 2
        )
        self.anim.setStartValue(start_rect)
        self.anim.setEndValue(end_rect)
        self.anim.start()

    def initUI(self):
        # Кнопки управления окном
        title_layout = QHBoxLayout()
        title_layout.addStretch()
        
        self.minimize_btn = QPushButton("─")
        self.minimize_btn.setFixedSize(30, 30)
        self.minimize_btn.clicked.connect(self.showMinimized)
        
        self.full_btn = QPushButton("O")
        self.full_btn.setFixedSize(30, 30)
        self.full_btn.clicked.connect(self.showMaximized)
        
        self.close_btn = QPushButton("✕")
        self.close_btn.setFixedSize(30, 30)
        self.close_btn.clicked.connect(self.close)
        
        title_layout.addWidget(self.minimize_btn)
        title_layout.addWidget(self.full_btn)
        title_layout.addWidget(self.close_btn)

        # Время (крупно, белым)
        self.time_label = QLabel()
        self.time_label.setStyleSheet("font-size: 48px; font-weight: bold; color: white;")
        
        # Дата
        self.date_label = QLabel()
        self.date_label.setStyleSheet("font-size: 20px; color: rgba(255,255,255,200);")
        self.update_date()
        
        # Погода
        self.weather_label = QLabel("Загрузка погоды...")
        self.weather_label.setStyleSheet("font-size: 22px; color: white;")
        
        self.city_label = QLabel(f"📍 {self.current_city}")
        self.city_label.setStyleSheet("font-size: 18px; color: rgba(255,255,255,180);")
        
        # Кнопки действий
        btn_layout = QHBoxLayout()
        
        self.refresh_weather_btn = QPushButton("🔄 Обновить")
        self.refresh_weather_btn.clicked.connect(self.update_weather)
        
        self.change_city_btn = QPushButton("📍 Сменить город")
        self.change_city_btn.clicked.connect(self.change_city)
        
        btn_layout.addWidget(self.refresh_weather_btn)
        btn_layout.addWidget(self.change_city_btn)
        
        button_style = """
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: none;
                border-radius: 8px;
                padding: 8px 15px;
                font-size: 14px;
                color: black;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 220);
            }
        """
        self.refresh_weather_btn.setStyleSheet(button_style)
        self.change_city_btn.setStyleSheet(button_style)

        # Основной layout
        main_layout = QVBoxLayout()
        main_layout.addLayout(title_layout)
        main_layout.addWidget(self.time_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.date_label, alignment=Qt.AlignCenter)
        main_layout.addSpacing(10)
        main_layout.addWidget(self.weather_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.city_label, alignment=Qt.AlignCenter)
        main_layout.addSpacing(10)
        main_layout.addLayout(btn_layout)
        
        self.setLayout(main_layout)

        # Стили для кнопок управления
        btn_style = """
            QPushButton {
                background-color: rgba(255, 255, 255, 80);
                color: white;
                border: none;
                font-size: 16px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton#close_btn:hover {
                background-color: rgba(255, 0, 0, 200);
            }
            QPushButton#minimize_btn:hover {
                background-color: rgba(255, 255, 255, 200);
                color: black;
            }
            QPushButton#full_btn:hover {
                background-color: rgba(255, 255, 255, 200);
                color: black;
            }
        """
        self.minimize_btn.setStyleSheet(btn_style)
        self.close_btn.setStyleSheet(btn_style)
        self.full_btn.setStyleSheet(btn_style)
        self.minimize_btn.setObjectName("minimize_btn")
        self.close_btn.setObjectName("close_btn")
        self.full_btn.setObjectName("full_btn")

        # Таймер для времени
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        current_time = QDateTime.currentDateTime()
        self.time_label.setText(current_time.toString("hh:mm:ss"))

    def update_date(self):
        now = datetime.now()
        self.date_label.setText(now.strftime("%A, %d %B %Y"))

    def update_weather(self):
        weather_info = get_weather(self.current_city)
        if weather_info:
            icon = get_weather_icon(weather_info)
            self.weather_label.setText(f"{icon} {weather_info}")
        else:
            self.weather_label.setText("⚠️ Ошибка получения погоды")

    def change_city(self):
        city, ok = QInputDialog.getText(self, "Сменить город", "Введите название города:")
        if ok and city.strip():
            self.current_city = city.strip()
            self.city_label.setText(f"📍 {self.current_city}")
            self.update_weather()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if event.pos().y() < 100:
                self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
                event.accept()
                
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.drag_position is not None:
            if event.pos().y() < 100:
                self.move(event.globalPos() - self.drag_position)
                event.accept()

if __name__ == '__main__':
    app = QApplication([])
    window = main_win()
    window.setGeometry(100, 100, 400, 450)
    window.show()
    app.exec_()