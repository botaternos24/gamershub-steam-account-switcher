from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QCheckBox
from PySide6.QtCore import Qt


class SettingsPage(QWidget):
    def __init__(self, go_back, toggle_theme):
        super().__init__()
        self.go_back = go_back
        self.toggle_theme = toggle_theme
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # ===== HEADER =====
        header = QHBoxLayout()

        back_btn = QPushButton("← Back")
        back_btn.clicked.connect(self.go_back)

        title = QLabel("Settings")
        title.setStyleSheet("font-size:18px; font-weight:600;")

        header.addWidget(back_btn)
        header.addWidget(title)
        header.addStretch()

        layout.addLayout(header)

        # ===== OPTIONS =====
        self.light_mode = QCheckBox("Enable Light Mode")
        self.light_mode.stateChanged.connect(self.toggle_theme)

        info = QLabel(
            "• Steam auto-detection\n"
            "• No passwords stored\n"
            "• Offline safe\n"
            "• Powered by GamersHub"
        )
        info.setStyleSheet("color:#9AA4B2;")

        layout.addWidget(self.light_mode)
        layout.addWidget(info)
        layout.addStretch()
