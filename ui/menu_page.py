from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton,
    QLabel, QHBoxLayout
)
from PySide6.QtCore import Qt
import webbrowser

from ui.status_dot import StatusDot


class MenuPage(QWidget):
    def __init__(
        self,
        open_steam,
        open_settings,
        open_fix,
        force_offline,
        restore_online,
        pause_updates,
        resume_updates
    ):
        super().__init__()

        self.force_offline = force_offline
        self.restore_online = restore_online
        self.pause_updates = pause_updates
        self.resume_updates = resume_updates

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(18)

        # ================= TITLE =================
        title = QLabel("GAMERSHUB")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:26px; font-weight:700;")

        # ================= STATUS =================
        self.steam_status = StatusDot("green")
        self.update_status = StatusDot("green")

        steam_row = self._status_row("Steam Network", self.steam_status)
        update_row = self._status_row("System Updates", self.update_status)

        # ================= BUTTONS =================
        steam_btn = QPushButton("🎮 Steam Account Switcher")
        offline_btn = QPushButton("🔌 Force Steam Offline")
        online_btn = QPushButton("🌐 Restore Steam Online")

        pause_updates_btn = QPushButton("⏸ Pause System Updates")
        resume_updates_btn = QPushButton("▶ Resume System Updates")

        site_btn = QPushButton("🌐 Buy New Games (Website)")
        wa_btn = QPushButton("💬 Buy New Games (WhatsApp)")
        settings_btn = QPushButton("⚙ Settings")

        fix_btn = QPushButton("🛠 Fix RDR2")
        fix_btn.setFixedHeight(48)

        buttons = [
            steam_btn,
            offline_btn,
            online_btn,
            pause_updates_btn,
            resume_updates_btn,
            site_btn,
            wa_btn,
            fix_btn,
            settings_btn
        ]

        for btn in buttons:
            btn.setFixedHeight(46)
            btn.setStyleSheet("""
                QPushButton {
                    background:#121826;
                    border-radius:10px;
                    font-size:14px;
                    color:white;
                }
                QPushButton:hover {
                    background:#1A1F2E;
                }
            """)

        # ================= CONNECTIONS =================
        steam_btn.clicked.connect(open_steam)
        settings_btn.clicked.connect(open_settings)
        fix_btn.clicked.connect(open_fix)

        offline_btn.clicked.connect(self._force_offline)
        online_btn.clicked.connect(self._restore_online)

        pause_updates_btn.clicked.connect(self._pause_updates)
        resume_updates_btn.clicked.connect(self._resume_updates)

        site_btn.clicked.connect(
            lambda: webbrowser.open("https://www.gamershubpcstore.store")
        )
        wa_btn.clicked.connect(
            lambda: webbrowser.open("https://wa.me/917477507677")
        )

        # ================= LAYOUT =================
        layout.addWidget(title)
        layout.addLayout(steam_row)
        layout.addLayout(update_row)
        layout.addWidget(steam_btn)
        layout.addWidget(offline_btn)
        layout.addWidget(online_btn)
        layout.addWidget(pause_updates_btn)
        layout.addWidget(resume_updates_btn)
        layout.addWidget(site_btn)
        layout.addWidget(wa_btn)
        layout.addWidget(fix_btn)
        layout.addWidget(settings_btn)

    # =====================================================
    # STATUS ROW
    # =====================================================
    def _status_row(self, text, dot):
        row = QHBoxLayout()
        label = QLabel(text)
        label.setStyleSheet("font-size:13px; color:#9AA4B2;")
        row.addWidget(label)
        row.addStretch()
        row.addWidget(dot)
        return row

    # =====================================================
    # ACTION WRAPPERS (UPDATE STATUS)
    # =====================================================
    def _force_offline(self):
        self.force_offline()
        self.steam_status.set_color("red")

    def _restore_online(self):
        self.restore_online()
        self.steam_status.set_color("green")

    def _pause_updates(self):
        self.pause_updates()
        self.update_status.set_color("red")

    def _resume_updates(self):
        self.resume_updates()
        self.update_status.set_color("green")
