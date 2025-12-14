from PySide6.QtWidgets import QLabel


class StatusDot(QLabel):
    def __init__(self, color="red"):
        super().__init__()
        self.setFixedSize(14, 14)
        self.set_color(color)

    def set_color(self, color):
        glow = {
            "red": "#FF3B3B",
            "green": "#00FF9C"
        }.get(color, "#FF3B3B")

        self.setStyleSheet(f"""
            QLabel {{
                background-color: {glow};
                border-radius: 7px;
                box-shadow: 0 0 8px {glow};
            }}
        """)
