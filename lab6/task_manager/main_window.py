from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QMessageBox,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        # Элементы интерфейса
        self.label_new_task = QLabel("Новая задача")

        self.input_task = QLineEdit()
        self.input_task.setPlaceholderText("Название задачи")

        self.btn_add = QPushButton("Добавить")

        self.task_list = QListWidget()

        self.btn_delete = QPushButton("Удалить")
        self.btn_clear = QPushButton("Очистить всё")

        self.label_count = QLabel("Количество задач: 0")

        # Компоновка
        # Ряд 1: подпись + поле ввода + кнопка «Добавить»
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.label_new_task)
        input_layout.addWidget(self.input_task)
        input_layout.addWidget(self.btn_add)

        # Ряд 2: кнопки работы со списком
        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_delete)
        buttons_layout.addWidget(self.btn_clear)

        # Основная вертикальная компоновка
        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.label_count)

        # Центральный виджет окна
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        # Сигналы
        self.btn_add.clicked.connect(self.add_task)

    def add_task(self):
        """Добавляет задачу из поля ввода в список.

        Пустая строка или строка из одних пробелов не добавляется —
        пользователю показывается предупреждение.
        """
        text = self.input_task.text().strip()

        if not text:
            QMessageBox.warning(
                self,
                "Пустая задача",
                "Введите название задачи",
            )
            return

        self.task_list.addItem(text)
        self.input_task.clear()
