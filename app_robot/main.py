import sys
from martypy import Marty

from PyQt6.QtWidgets import (QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget,
                              QMessageBox, QLineEdit, QHBoxLayout, QLabel, QTextEdit)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from robot_controller import MartyConnection
from robot_controller import ControlMarty







class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Marty Controller")
        self.setGeometry(200, 200, 400, 600)
        self.marty = None
        self.controlMarty = None
       
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setFocus()

       
        self.label = QLabel("Contrôle de Marty ")
        self.label.setFont(QFont("Arial", 40))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # IP + bouton connexion
        ip_layout = QHBoxLayout()
        self.ip_input = QLineEdit(placeholderText="Entrez l'adresse IP")
        self.ip_input.setFixedWidth(150)
        connect_btn = QPushButton(" Connecter")
        
        connect_btn.clicked.connect(self.on_connect)
        ip_layout.addWidget(self.ip_input)
        ip_layout.addWidget(connect_btn)

        
        self.status_label = QLabel("Non connecté")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Boutons utilitaires
        battery_btn = QPushButton(" Batterie")
        battery_btn.clicked.connect(self.show_battery)

        check_calib_btn = QPushButton(" Calibration")
        check_calib_btn.clicked.connect(self.check_calibration)

        circle_dance_btn = QPushButton(" Circle Dance")
        circle_dance_btn.clicked.connect(self.circle_dance)
        stop_btn = QPushButton("⏹️ Stop")
        stop_btn.clicked.connect(self.on_stop)

        disconnect_btn = QPushButton("🔌 Déconnecter")
        disconnect_btn.clicked.connect(self.on_disconnect)

     

        # Boutons de mouvement
        movement_layout = QHBoxLayout()
        self.btn_left = QPushButton("⬅️ Gauche")
        
        self.btn_left.clicked.connect(self.on_move_left)
        self.btn_forward = QPushButton("⬆️ Avancer")
        self.btn_forward.clicked.connect(self.on_move_forward)
        self.btn_backward = QPushButton("⬇️ Reculer")
        self.btn_backward.clicked.connect(self.on_move_backward)
        self.btn_right = QPushButton("➡️ Droite")
        self.btn_right.clicked.connect(self.on_move_right)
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
        layout.addWidget(check_calib_btn)
        layout.addWidget(circle_dance_btn)
        layout.addLayout(movement_layout)
        layout.addWidget(self.log_box)
        self.setLayout(layout)
        layout.addWidget(stop_btn)
        layout.addWidget(disconnect_btn)



    def on_connect(self):
        ip = self.ip_input.text().strip()
        if not ip:
            self.log("Entrez une adresse IP")
            return
        try:
            self.marty_connection = MartyConnection(ip)
            marty = self.marty_connection.connect()
            self.controlMarty = ControlMarty(marty)
            self.status_label.setText("Connecté à " + ip)
            self.log("Connecté à Marty (" + ip + ")")
        except Exception as e:
                self.status_label.setText("Connexion échouée")
                self.log("Erreur : " + str(e))







    def on_move_forward(self):
        if not self.controlMarty: self.log("Marty non connecté"); return
        self.controlMarty.move_forward()
        self.log("Avancer")

    def on_move_backward(self):
        if not self.controlMarty: self.log("Marty non connecté"); return
        self.controlMarty.move_backward()
        self.log("Reculer")

    def on_move_left(self):
        if not self.controlMarty: self.log("Marty non connecté"); return
        self.controlMarty.move_left()
        self.log("Gauche")

    def on_move_right(self):
        if not self.controlMarty: self.log("Marty non connecté"); return
        self.controlMarty.move_right()
        self.log("Droite")            

        
        

    

    
    

 

    def show_battery(self):
        if not self.controlMarty: self.log("⚠️ Marty non connecté"); return
        try:
            battery = self.controlMarty.show_battery()
            self.log(f"🔋 Batterie : {battery}%")
        except Exception as e:
            self.log(f"Erreur batterie : {e}")
    
    def check_calibration(self):
        if not self.controlMarty:
            self.log("⚠️ Marty non connecté")
            return
        self.log(" Calibration OK")

 

    def circle_dance(self):
        if not self.controlMarty: 
            self.log("⚠️ Marty non connecté")
            return
        try:
            self.controlMarty.circle_dance() 
            self.log(" Circle Dance!")
        except Exception as e:
            self.log(f"Erreur : {e}")        

    

    # ── Clavier ───────────────────────────────────────────────────────

    def keyPressEvent(self, event):
        key = event.key()
        if key == Qt.Key.Key_Z:
            self.on_move_forward()
        elif key == Qt.Key.Key_S:
            self.on_move_backward()
        elif key == Qt.Key.Key_Q:
            self.on_move_left()
        elif key == Qt.Key.Key_D:
            self.on_move_right()
        elif key == Qt.Key.Key_C:
            self.circle_dance()  

   
    def on_stop(self):
        if not self.controlMarty:
             self.log("⚠️ Marty non connecté")
             return
        try:
            self.controlMarty.stop()
            self.log("⏹️ Stop !")
        except Exception as e:
            self.log(f"Erreur stop : {e}")

    def on_disconnect(self):
        if not self.controlMarty:
            self.log(" Marty non connecté") 
            return
        try:
            self.controlMarty.disconnect()
            self.controlMarty = None  # remet à None après déconnexion
            self.status_label.setText("Non connecté")
            self.log("🔌 Déconnecté")
        except Exception as e:
            self.log(f"Erreur déconnexion : {e}")              

    # ── Log ────────────────────────────────────────────────────────────────────

    def log(self, message):
        self.log_box.append(message)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())