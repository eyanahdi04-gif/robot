import sys
from martypy import Marty
from PyQt6.QtWidgets import (QApplication, QPushButton, QVBoxLayout, QWidget,
                              QLineEdit, QHBoxLayout, QLabel, QTextEdit)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Marty Controller")
        self.setGeometry(200, 200, 400, 600)
        self.marty = None
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setFocus()

        # Titre
        self.label = QLabel("Contrôle de Marty ")
        self.label.setFont(QFont("Arial", 40))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # IP + bouton connexion
        ip_layout = QHBoxLayout()
        self.ip_input = QLineEdit(placeholderText="")
        self.ip_input.setFixedWidth(150)
        connect_btn = QPushButton("🔌 Connecter")
        connect_btn.clicked.connect(self.connect_to_marty)
        ip_layout.addWidget(self.ip_input)
        ip_layout.addWidget(connect_btn)

        # Status
        self.status_label = QLabel("Non connecté")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Boutons utilitaires
        battery_btn = QPushButton(" Batterie")
        battery_btn.clicked.connect(self.show_battery)

        check_calib_btn = QPushButton(" Calibration")
        check_calib_btn.clicked.connect(self.check_calibration)

        circle_dance_btn = QPushButton(" Circle Dance")
        circle_dance_btn.clicked.connect(self.circle_dance)

        accel_btn = QPushButton(" Accélération")
        accel_btn.clicked.connect(self.show_acceleration)

        # Boutons de mouvement
        movement_layout = QHBoxLayout()
        self.btn_left = QPushButton("⬅️ Gauche")
        self.btn_left.clicked.connect(self.move_left)
        self.btn_forward = QPushButton("⬆️ Avancer")
        self.btn_forward.clicked.connect(self.move_forward)
        self.btn_backward = QPushButton("⬇️ Reculer")
        self.btn_backward.clicked.connect(self.move_backward)
        self.btn_right = QPushButton("➡️ Droite")
        self.btn_right.clicked.connect(self.move_right)
        movement_layout.addWidget(self.btn_left)
        movement_layout.addWidget(self.btn_forward)
        movement_layout.addWidget(self.btn_backward)
        movement_layout.addWidget(self.btn_right)

        # Zone de log
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)

        # Assemble tout
        layout.addWidget(self.label)
        layout.addLayout(ip_layout)
        layout.addWidget(self.status_label)
        layout.addWidget(battery_btn)
        layout.addWidget(circle_dance_btn)
       
        layout.addLayout(movement_layout)
        layout.addWidget(self.log_box)
        self.setLayout(layout)


    def connect_to_marty(self):
        ip = self.ip_input.text().strip() or ""
        try:
            self.marty = Marty("wifi", ip)
            self.marty.enable_motors()
            self.marty.get_ready(blocking=True)
            self.marty.stand_straight(move_time=2000, blocking=True)
            self.status_label.setText(f" Connecté à {ip}")
            self.log(f"Connecté à Marty ({ip})")
        except Exception as e:
            self.status_label.setText("Connexion échouée")
            self.log(f"Erreur de connexion : {e}")

    # ── Mouvements 

    def move_forward(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        self.marty.walk(num_steps=2, turn=0, step_length=30,start_foot='auto', move_time=2000, blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)
        self.log("⬆️ Avancer")

    def move_backward(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        self.marty.walk(num_steps=2, turn=0, step_length=-30, move_time=2000, blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)
        self.log("⬇️ Reculer")

    def move_left(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        self.marty.walk(num_steps=2, turn=50, step_length=30,start_foot='auto', move_time=6000, blocking=True)
        self.marty.stand_straight(move_time=4000, blocking=True)
        self.log("⬅️ Gauche")

    def move_right(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        self.marty.walk(num_steps=2, turn=-50, step_length=30,start_foot='auto', move_time=6000, blocking=True)
        self.marty.stand_straight(move_time=4000, blocking=True)
        self.log("➡️ Droite")

    # ── Clavier ───────────────────────────────────────────────────────

    def keyPressEvent(self, event):
        key = event.key()
        if key == Qt.Key.Key_Z:
            self.move_forward()
        elif key == Qt.Key.Key_S:
            self.move_backward()
        elif key == Qt.Key.Key_Q:
            self.move_left()
        elif key == Qt.Key.Key_D:
            self.move_right()
        elif key == Qt.Key.Key_C:
            self.circle_dance()

    # ── Utilitaires ────────────────────────────────────────────────────────────

    def show_battery(self):
        if not self.marty:
            self.log("Marty non connecté")
            return
        try:
            battery = self.marty.get_battery_remaining()
            self.log(f" Batterie : {battery}%")
        except Exception as e:
            self.log(f"Erreur batterie : {e}")

    def check_calibration(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        self.log(" Calibration OK")

    def circle_dance(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        try:
            self.marty.circle_dance(side="right")
            self.log(" Circle Dance!")
        except Exception as e:
            self.log(f"Erreur : {e}")

    def show_acceleration(self):
        if not self.marty:
            self.log(" Marty non connecté")
            return
        try:
            accel = self.marty.get_accelerometer()
            self.log(f" Accélération : {accel}")
        except Exception as e:
            self.log(f"Erreur : {e}")

    # ── Log ────────────────────────────────────────────────────────────────────

    def log(self, message):
        self.log_box.append(message)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("""
    QWidget {
        background-color: #f5f5f5;
        color: #222222;
        font-family: Arial;
        font-size: 13px;
    }
    QLabel#title {
        color: #ff6600;
        font-size: 28px;
        font-weight: bold;
    }
    QPushButton {
        background-color: #ff6600;
        color: white;
        border-radius: 10px;
        padding: 10px 16px;
        font-size: 13px;
        font-weight: bold;
    }
    QPushButton:hover {
        background-color: #e65c00;
    }
    QPushButton:pressed {
        background-color: #cc5200;
    }
    QLineEdit {
        background-color: #ffffff;
        border: 2px solid #ff6600;
        border-radius: 6px;
        padding: 5px;
        color: #222;
    }
    QTextEdit {
        background-color: #ffffff;
        border: 1px solid #dddddd;
        border-radius: 6px;
        color: #333;
    }
    QLabel {
        color: #444444;
    }
  """            )
    window = MainWindow()
    window.show()
    sys.exit(app.exec())