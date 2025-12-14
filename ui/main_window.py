from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QStackedWidget, QPushButton,
    QSystemTrayIcon, QMenu
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QAction

from ui.menu_page import MenuPage
from ui.settings_page import SettingsPage
from ui.steam_switcher import SteamSwitcherWidget
from ui.fix_rdr2_page import FixRDR2Page

from core.steam_detector import detect_steam_path
from core.steam_offline import enable_steam_offline, disable_steam_offline
from core.system_updates import pause_windows_updates, resume_windows_updates


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("GamersHub Account Switcher")
        self.setFixedSize(900, 620)
        self.setWindowFlags(Qt.FramelessWindowHint)

        self.dark_mode = True

        # ================= STACK =================
        self.stack = QStackedWidget()

        # ================= PAGES =================
        self.menu_page = MenuPage(
            open_steam=self.show_steam,
            open_settings=self.show_settings,
            force_offline=self.force_steam_offline,
            restore_online=self.restore_steam_online,
            pause_updates=self.pause_system_updates,
            resume_updates=self.resume_system_updates,
            open_fix=self.show_fix
        )

        self.steam_page = SteamSwitcherWidget(self.show_menu)
        self.settings_page = SettingsPage(self.show_menu, self.toggle_theme)
        self.fix_page = FixRDR2Page(self.show_menu)

        self.stack.addWidget(self.menu_page)
        self.stack.addWidget(self.steam_page)
        self.stack.addWidget(self.settings_page)
        self.stack.addWidget(self.fix_page)

        # ================= ROOT =================
        container = QWidget()
        root = QVBoxLayout(container)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self.build_window_controls())
        root.addWidget(self.stack)

        self.setCentralWidget(container)
        self.apply_theme()

        # 🔴 INIT TRAY (IMPORTANT)
        self.init_tray()

    # =====================================================
    # WINDOW CONTROLS
    # =====================================================
    def build_window_controls(self):
        bar = QWidget()
        bar.setFixedHeight(36)

        layout = QHBoxLayout(bar)
        layout.setContentsMargins(0, 0, 10, 0)
        layout.addStretch()

        min_btn = QPushButton("—")
        close_btn = QPushButton("✕")

        for btn in (min_btn, close_btn):
            btn.setFixedSize(36, 28)
            btn.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    color: #E10600;
                    font-size: 14px;
                    border-radius: 6px;
                }
                QPushButton:hover {
                    background: #1A1F2E;
                    color: white;
                }
            """)

        min_btn.clicked.connect(self.showMinimized)
        close_btn.clicked.connect(self.close)

        layout.addWidget(min_btn)
        layout.addWidget(close_btn)
        return bar

    # =====================================================
    # NAVIGATION
    # =====================================================
    def show_menu(self):
        self.stack.setCurrentWidget(self.menu_page)

    def show_steam(self):
        self.stack.setCurrentWidget(self.steam_page)

    def show_settings(self):
        self.stack.setCurrentWidget(self.settings_page)

    def show_fix(self):
        self.stack.setCurrentWidget(self.fix_page)

    # =====================================================
    # STEAM OFFLINE
    # =====================================================
    def force_steam_offline(self):
        steam_path = detect_steam_path()
        if steam_path:
            enable_steam_offline(steam_path)

    def restore_steam_online(self):
        disable_steam_offline()

    # =====================================================
    # SYSTEM UPDATES
    # =====================================================
    def pause_system_updates(self):
        pause_windows_updates()

    def resume_system_updates(self):
        resume_windows_updates()

    # =====================================================
    # THEME
    # =====================================================
    def toggle_theme(self, state):
        self.dark_mode = not bool(state)
        self.apply_theme()

    def apply_theme(self):
        if self.dark_mode:
            self.setStyleSheet("""
                QWidget {
                    background-color: #0B0E13;
                    color: white;
                    font-family: Segoe UI;
                }
            """)
        else:
            self.setStyleSheet("""
                QWidget {
                    background-color: #F5F7FA;
                    color: #111;
                    font-family: Segoe UI;
                }
            """)

    # =====================================================
    # TRAY
    # =====================================================
    def init_tray(self):
        self.tray = QSystemTrayIcon(self)
        self.tray.setIcon(QIcon("assets/icon.ico"))
        self.tray.setToolTip("GamersHub Account Switcher")

        menu = QMenu()

        menu.addAction(QAction("Open App", self, triggered=self.show_from_tray))
        menu.addSeparator()
        menu.addAction(QAction("Steam Account Switcher", self, triggered=self.show_steam))
        menu.addAction(QAction("Settings", self, triggered=self.show_settings))
        menu.addSeparator()
        menu.addAction(QAction("Exit", self, triggered=self.exit_app))

        self.tray.setContextMenu(menu)
        self.tray.activated.connect(self.on_tray_click)
        self.tray.show()

    def show_from_tray(self):
        self.show()
        self.raise_()
        self.activateWindow()

    def on_tray_click(self, reason):
        if reason == QSystemTrayIcon.Trigger:
            self.show_from_tray()

    def exit_app(self):
        self.tray.hide()
        QMainWindow.close(self)

    # =====================================================
    # CLOSE → TRAY
    # =====================================================
    def closeEvent(self, event):
        event.ignore()
        self.hide()
        if hasattr(self, "tray"):
            self.tray.showMessage(
                "GamersHub Account Switcher",
                "App is running in tray",
                QSystemTrayIcon.Information,
                2000
            )
