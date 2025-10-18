import sys
import json
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QLabel, QComboBox, QListWidget,
                             QPushButton, QMessageBox, QListWidgetItem, QFileDialog)
from PyQt5.QtCore import Qt

class Book:
    def __init__(self, title, author, year, genre):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre

    def get_info(self):
        return f"Автор: {self.author}\nГод издания: {self.year}\nЖанр: {self.genre}"

class LibraryApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.books = []
        self.sorted_alphabetically = False
        self.initUI()
        self.load_json_file()

    def initUI(self):
        self.setWindowTitle('Библиотека книг')
        self.setFixedSize(700, 550)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        title_label = QLabel('Библиотека книг')
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet('font-size: 18px; font-weight: bold; margin: 10px;')
        layout.addWidget(title_label)

        genre_layout = QHBoxLayout()
        genre_label = QLabel('Выберите жанр:')
        self.genre_combo = QComboBox()
        self.genre_combo.currentTextChanged.connect(self.filter_books)
        genre_layout.addWidget(genre_label)
        genre_layout.addWidget(self.genre_combo)
        genre_layout.addStretch()
        layout.addLayout(genre_layout)

        control_layout = QHBoxLayout()

        self.sort_button = QPushButton('Сортировать по алфавиту')
        self.sort_button.clicked.connect(self.toggle_sort)
        control_layout.addWidget(self.sort_button)

        reset_button = QPushButton('Сбросить фильтры')
        reset_button.clicked.connect(self.reset_filters)
        control_layout.addWidget(reset_button)

        control_layout.addStretch()
        layout.addLayout(control_layout)

        books_label = QLabel('Книги:')
        self.books_list = QListWidget()
        self.books_list.itemDoubleClicked.connect(self.show_book_info)
        layout.addWidget(books_label)
        layout.addWidget(self.books_list)

        self.status_label = QLabel('Загрузите файл с данными о книгах')
        self.status_label.setStyleSheet('color: gray; font-size: 12px;')
        layout.addWidget(self.status_label)

    def load_json_file(self, filename=None):
        try:
            if filename is None:
                filename, _ = QFileDialog.getOpenFileName(
                    self, 'Выберите JSON файл', '', 'JSON Files (*.json)'
                )
                if not filename:
                    return

            with open(filename, 'r', encoding='utf-8') as file:
                data = json.load(file)

            self.books = []
            for item in data:
                book = Book(
                    title=item['title'],
                    author=item['author'],
                    year=item['year'],
                    genre=item['genre']
                )
                self.books.append(book)
            self.update_genre_combo()
            self.filter_books("Все")
            self.status_label.setText(f'Успешно загружено {len(self.books)} книг из {filename}')

        except Exception as e:
            QMessageBox.warning(self, 'Ошибка', f'Не удалось загрузить JSON файл: {str(e)}')

    def update_genre_combo(self):
        self.genre_combo.clear()
        genres = set(book.genre for book in self.books)
        self.genre_combo.addItems(["Все"] + sorted(genres))

    def filter_books(self, genre):
        if not self.books:
            return

        if genre == "Все":
            filtered_books = self.books
        else:
            filtered_books = [book for book in self.books if book.genre == genre]

        self.display_books(filtered_books)
        self.update_status(len(filtered_books))

    def display_books(self, books):
        self.books_list.clear()

        if self.sorted_alphabetically:
            books = sorted(books, key=lambda x: x.title)

        for book in books:
            item_text = f"{book.title} ({book.author}, {book.year})"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, book)
            self.books_list.addItem(item)

    def toggle_sort(self):
        if not self.books:
            QMessageBox.warning(self, 'Ошибка', 'Нет данных для сортировки')
            return

        self.sorted_alphabetically = not self.sorted_alphabetically

        if self.sorted_alphabetically:
            self.sort_button.setText('Отменить сортировку')
        else:
            self.sort_button.setText('Сортировать по алфавиту')

        current_genre = self.genre_combo.currentText()
        self.filter_books(current_genre)

    def reset_filters(self):
        if not self.books:
            return

        self.genre_combo.setCurrentText("Все")
        self.sorted_alphabetically = False
        self.sort_button.setText('Сортировать по алфавиту')
        self.filter_books("Все")

    def show_book_info(self, item):
        book = item.data(Qt.UserRole)
        if book:
            QMessageBox.information(
                self,
                f"Информация о книге: {book.title}",
                book.get_info(),
                QMessageBox.Ok
            )

    def update_status(self, count):
        if not self.books:
            return
        genre = self.genre_combo.currentText()
        sort_status = " (отсортировано)" if self.sorted_alphabetically else ""
        self.status_label.setText(
            f"Найдено книг: {count} | Жанр: {genre}{sort_status} | "
            "Двойной клик по книге для просмотра информации"
        )

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    library_app = LibraryApp()
    library_app.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()