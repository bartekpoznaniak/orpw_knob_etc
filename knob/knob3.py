import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QDial, QLabel
from PyQt6.QtCore import Qt

class KnobApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Desktop Knob")
        self.setGeometry(100, 100, 200, 250)

        layout = QVBoxLayout()

        # Tworzenie pokrętła (QDial)
        self.dial = QDial()
        self.dial.setRange(0, 100)
        self.dial.setValue(50)
        self.dial.setNotchesVisible(True) # Widoczna skala
        
        # Etykieta wyświetlająca wartość
        self.label = QLabel("Wartość: 50")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Połączenie zmiany wartości z funkcją
        self.dial.valueChanged.connect(self.update_label)

        layout.addWidget(self.dial)
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update_label(self, value):
        self.label.setText(f"Wartość: {value}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KnobApp()
    window.show()
    sys.exit(app.exec())

