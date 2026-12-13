from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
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

        # строка ввода + кнопка 
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.label_new_task)
        input_layout.addWidget(self.input_task)
        input_layout.addWidget(self.btn_add)

        # строка кнопок работы со списком
        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_delete)
        buttons_layout.addWidget(self.btn_clear)

        # основная вертикальная компоновка
        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.label_count)

        # центральный виджет
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
