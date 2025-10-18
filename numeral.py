import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QLabel, QLineEdit, QComboBox,
                             QPushButton, QTextEdit, QMessageBox, QFrame)

from numeral_systems import convert_number

class NumeralSystemConverter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Системы счисления - переводы')
        self.setFixedSize(400, 200)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        number_layout = QHBoxLayout()
        number_label = QLabel('Число:')
        number_label.setFixedWidth(60)
        self.number_input = QLineEdit()
        self.number_input.setText('FF')
        number_layout.addWidget(number_label)
        number_layout.addWidget(self.number_input)
        layout.addLayout(number_layout)

        systems_layout = QHBoxLayout()
        from_label = QLabel('Из (с.с.):')
        from_label.setFixedWidth(60)
        self.from_combo = QComboBox()
        self.from_combo.addItems([str(i) for i in range(2, 17)])
        self.from_combo.setCurrentText('16')
        systems_layout.addWidget(from_label)
        systems_layout.addWidget(self.from_combo)
        systems_layout.addStretch()

        to_label = QLabel('В (с.с.):')
        to_label.setFixedWidth(60)
        self.to_combo = QComboBox()
        self.to_combo.addItems([str(i) for i in range(2, 17)])
        self.to_combo.setCurrentText('8')
        systems_layout.addWidget(to_label)
        systems_layout.addWidget(self.to_combo)
        layout.addLayout(systems_layout)

        self.convert_button = QPushButton('Преобразовать')
        self.convert_button.clicked.connect(self.convert_number)
        self.convert_button.setFixedHeight(35)
        layout.addWidget(self.convert_button)

        result_layout = QHBoxLayout()
        result_label = QLabel('Итог:')
        result_label.setFixedWidth(60)
        self.result_text = QTextEdit()
        self.result_text.setMaximumHeight(30)
        self.result_text.setReadOnly(True)
        result_layout.addWidget(result_label)
        result_layout.addWidget(self.result_text)
        result_layout.setStretchFactor(self.result_text, 1)
        layout.addLayout(result_layout)

        self.update_result()

    def convert_number(self):
        self.update_result()

    def update_result(self):
        number = self.number_input.text().strip()
        from_base_str = self.from_combo.currentText().strip()
        to_base_str = self.to_combo.currentText().strip()

        if not number:
            self.result_text.setPlainText('Введите число для преобразования')
            return

        try:
            from_base_val = int(from_base_str)
            to_base_val = int(to_base_str)
            result = convert_number(number, from_base_val, to_base_val)
            self.result_text.setPlainText(result)

        except ValueError:
            self.result_text.setPlainText('Некорректное основание системы счисления')
        except Exception as e:
            self.result_text.setPlainText(f'Ошибка: {str(e)}')

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    converter = NumeralSystemConverter()
    converter.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()