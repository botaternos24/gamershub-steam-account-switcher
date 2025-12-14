from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout, QVBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

from core.avatar_loader import get_avatar_path


class AccountCard(QWidget):
    def __init__(self, account, steam_path, switch_callback):
        super().__init__()

        self.account = account
        self.steam_path = steam_path
        self.switch_callback = switch_callback

        self.setFixedHeight(90)
        self.setCursor(Qt.PointingHandCursor)

        self.init_ui()
        self.apply_style(account["most_recent"])

    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(12)

        # ===== AVATAR =====
        avatar = QLabel()
        avatar.setFixedSize(48, 48)

        avatar_path = get_avatar_path(self.steam_path, self.account["steamid"])
        if avatar_path:
            pix = QPixmap(avatar_path).scaled(
                48, 48, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation
            )
        else:
            pix = QPixmap("assets/default_avatar.png")

        avatar.setPixmap(pix)
        avatar.setStyleSheet("border-radius:24px;")

        # ===== TEXT =====
        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)

        username = QLabel(self.account["username"])
        username.setStyleSheet("font-size:16px; font-weight:600;")

        status = QLabel(
            "Active Account" if self.account["most_recent"] else "Click to switch"
        )
        status.setStyleSheet(
            "color:#00FF9C;" if self.account["most_recent"] else "color:#9AA4B2;"
        )

        text_layout.addWidget(username)
        text_layout.addWidget(status)

        layout.addWidget(avatar)
        layout.addLayout(text_layout)
        layout.addStretch()

    def mousePressEvent(self, event):
        if not self.account["most_recent"]:
            self.switch_callback(self.account)

    def apply_style(self, active):
        self.setStyleSheet(f"""
        QWidget {{
            background-color: {'#1A1F2E' if active else '#121826'};
            border-radius: 10px;
        }}
        """)
