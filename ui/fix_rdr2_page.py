from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFileDialog, QMessageBox
)
from PySide6.QtCore import Qt
import os
import shutil


class FixRDR2Page(QWidget):
    def __init__(self, go_back):
        super().__init__()
        self.go_back = go_back
        self.target_dir = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Header
        header = QHBoxLayout()
        back_btn = QPushButton("← Back")
        back_btn.clicked.connect(self.go_back)
        title = QLabel("Fix RDR2")
        title.setStyleSheet("font-size:18px; font-weight:600;")
        header.addWidget(back_btn)
        header.addWidget(title)
        header.addStretch()
        layout.addLayout(header)

        # Path label
        self.path_label = QLabel("No directory selected")
        self.path_label.setStyleSheet("color:#9AA4B2;")
        layout.addWidget(self.path_label)

        # Browse
        browse_btn = QPushButton("Select RDR2 Directory")
        browse_btn.clicked.connect(self.select_directory)
        layout.addWidget(browse_btn)

        # Solve
        solve_btn = QPushButton("Solve")
        solve_btn.setStyleSheet("background:#E10600; color:white; height:36px;")
        solve_btn.clicked.connect(self.solve)
        layout.addWidget(solve_btn)

        layout.addStretch()

    def select_directory(self):
        path = QFileDialog.getExistingDirectory(self, "Select RDR2 Folder")
        if path:
            self.target_dir = path
            self.path_label.setText(path)

    def solve(self):
        if not self.target_dir:
            QMessageBox.warning(self, "Error", "Please select game directory")
            return

        fix_dir = os.path.join(os.getcwd(), "Fix")

        if not os.path.exists(fix_dir):
            QMessageBox.critical(self, "Error", "Fix folder not found")
            return

        try:
            for item in os.listdir(fix_dir):
                src = os.path.join(fix_dir, item)
                dst = os.path.join(self.target_dir, item)

                if os.path.isdir(src):
                    shutil.copytree(src, dst, dirs_exist_ok=True)
                else:
                    shutil.copy2(src, dst)

            QMessageBox.information(self, "Success", "Fix applied successfully")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
