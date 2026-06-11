import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTextEdit, QFileDialog,
    QGroupBox, QListWidget, QListWidgetItem,
    QFrame, QTableWidget, QTableWidgetItem, QHeaderView
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QObject
from PyQt6.QtGui import QFont, QColor

from battle_server import BattleServer


class ServerSignals(QObject):
    log_signal = pyqtSignal(str)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.server = BattleServer()


        self.signals = ServerSignals()
        self.signals.log_signal.connect(self.add_log)
        self.server.log_callback = self.signals.log_signal.emit

        self.setup_ui()
        self._start_timer()

    def setup_ui(self):
        self.setWindowTitle("Dance Battle — Serveur Arbitre")
        self.setMinimumSize(900, 680)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 12, 12, 12)

     
        title = QLabel("Dance Battle — Serveur Arbitre")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        f = QFont(); f.setPointSize(15); f.setBold(True)
        title.setFont(f)
        title.setStyleSheet("color: #185FA5; padding: 6px;")
        main_layout.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("color: #CCCCCC;")
        main_layout.addWidget(sep)

        main_layout.addWidget(self._build_battle_file_section())

        middle = QHBoxLayout()
        middle.addWidget(self._build_robots_section(), stretch=1)
        middle.addWidget(self._build_scores_section(), stretch=2)
        main_layout.addLayout(middle)

        main_layout.addWidget(self._build_logs_section())

        self.status_label = QLabel("⛔  Serveur arrêté")
        self.status_label.setStyleSheet(
            "color: white; background: #E24B4A;"
            "padding: 4px 10px; border-radius: 3px;"
        )
        main_layout.addWidget(self.status_label)

