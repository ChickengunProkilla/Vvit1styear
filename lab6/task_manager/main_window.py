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

        self.init_ui()
        self.connect_signals()
        self.update_counter()

    # Инициализация интерфейса
    def init_ui(self):
        """Создаёт все виджеты и размещает их в окне."""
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
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.label_new_task)
        input_layout.addWidget(self.input_task)
        input_layout.addWidget(self.btn_add)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_delete)
        buttons_layout.addWidget(self.btn_clear)

        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.label_count)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    # Подключение сигналов
    def connect_signals(self):
        """Связывает сигналы виджетов с методами-обработчиками."""
        self.btn_add.clicked.connect(self.add_task)
        self.input_task.returnPressed.connect(self.add_task)
        self.btn_delete.clicked.connect(self.delete_task)
        self.btn_clear.clicked.connect(self.clear_tasks)

    # Обработчики действий пользователя
    def add_task(self):
        """Добавляет задачу из поля ввода в список."""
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
        self.update_counter()

    def delete_task(self):
        """Удаляет выбранную задачу после подтверждения."""
        current_item = self.task_list.currentItem()

        if current_item is None:
            QMessageBox.warning(
                self,
                "Задача не выбрана",
                "Выберите задачу для удаления",
            )
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение удаления",
            f"Удалить задачу «{current_item.text()}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if reply != QMessageBox.StandardButton.Yes:
            return

        row = self.task_list.row(current_item)
        self.task_list.takeItem(row)
        self.update_counter()

    def clear_tasks(self):
        """Очищает список задач после подтверждения."""
        if self.task_list.count() == 0:
            QMessageBox.warning(
                self,
                "Список пуст",
                "Нет задач для очистки",
            )
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение очистки",
            "Удалить все задачи?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if reply != QMessageBox.StandardButton.Yes:
            return

        self.task_list.clear()
        self.update_counter()

    def update_counter(self):
        """Обновляет QLabel с количеством задач в списке."""
        count = self.task_list.count()
        self.label_count.setText(f"Количество задач: {count}")
