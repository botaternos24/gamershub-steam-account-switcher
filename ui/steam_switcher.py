from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QPushButton, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

from core.steam_detector import detect_steam_path
from core.steam_reader import read_steam_accounts
from core.steam_switcher import (
    close_steam,
    set_autologin_user,
    set_most_recent_user,
    start_steam
)
from ui.account_card import AccountCard


class SteamSwitcherWidget(QWidget):
    def __init__(self, go_back):
        super().__init__()
        self.go_back = go_back
        self.steam_path = None
        self.init_ui()
        self.load_accounts()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # ===== HEADER =====
        header = QHBoxLayout()

        back_btn = QPushButton("← Back")
        back_btn.clicked.connect(self.go_back)

        logo = QLabel()
        logo.setPixmap(QPixmap("assets/logo.png").scaled(36, 36, Qt.KeepAspectRatio))

        title = QLabel("Steam Account Switcher")
        title.setStyleSheet("font-size:18px; font-weight:600;")

        header.addWidget(back_btn)
        header.addWidget(logo)
        header.addWidget(title)
        header.addStretch()

        add_btn = QPushButton("+ Add Account")
        add_btn.clicked.connect(self.add_account)
        header.addWidget(add_btn)

        layout.addLayout(header)

        # ===== ACCOUNTS =====
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border:none;")

        self.list_widget = QWidget()
        self.list_layout = QVBoxLayout(self.list_widget)
        self.list_layout.setSpacing(12)
        self.list_layout.addStretch()

        self.scroll.setWidget(self.list_widget)
        layout.addWidget(self.scroll, 1)

        # ===== WATERMARK =====
        watermark = QLabel("GamersHubPCStore.store")
        watermark.setAlignment(Qt.AlignRight)
        watermark.setStyleSheet("color:rgba(255,255,255,40); font-size:11px;")
        layout.addWidget(watermark)

    # ---------- LOGIC ----------
    def load_accounts(self):
        self.clear_accounts()
        self.steam_path = detect_steam_path()

        if not self.steam_path:
            self.list_layout.addWidget(QLabel("Steam not found"))
            return

        for acc in read_steam_accounts(self.steam_path):
            card = AccountCard(acc, self.steam_path, self.switch_account)
            self.list_layout.insertWidget(0, card)

    def clear_accounts(self):
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def switch_account(self, account):
        close_steam()
        set_autologin_user(account["username"])
        set_most_recent_user(self.steam_path, account["steamid"])
        start_steam(self.steam_path)
        self.load_accounts()

    def add_account(self):
        close_steam()
        start_steam(self.steam_path)
