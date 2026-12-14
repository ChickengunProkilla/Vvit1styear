from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QComboBox,
    QMessageBox,
)
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(560, 420)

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

        self.combo_category = QComboBox()
        self.combo_category.addItems(["Работа", "Учёба", "Личное"])

        self.combo_priority = QComboBox()
        self.combo_priority.addItems(["Низкий", "Средний", "Высокий"])

        self.btn_add = QPushButton("Добавить")

        self.task_list = QListWidget()

        self.btn_delete = QPushButton("Удалить")
        self.btn_clear = QPushButton("Очистить всё")

        self.label_count = QLabel("Количество задач: 0")
        self.label_done = QLabel("Выполнено: 0")

        # Компоновка
        # Ряд 1: ввод задачи + выбор категории и приоритета + кнопка
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.label_new_task)
        input_layout.addWidget(self.input_task)
        input_layout.addWidget(self.combo_category)
        input_layout.addWidget(self.combo_priority)
        input_layout.addWidget(self.btn_add)

        # Ряд 2: кнопки работы со списком
        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_delete)
        buttons_layout.addWidget(self.btn_clear)

        # Ряд 3: счётчики
        counters_layout = QHBoxLayout()
        counters_layout.addWidget(self.label_count)
        counters_layout.addStretch()
        counters_layout.addWidget(self.label_done)

        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addLayout(counters_layout)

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
        self.task_list.itemChanged.connect(self.on_item_changed)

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

        category = self.combo_category.currentText()
        priority = self.combo_priority.currentText()

        item = QListWidgetItem(f"[{category}] ({priority}) {text}")
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        item.setCheckState(Qt.CheckState.Unchecked)

        self.task_list.addItem(item)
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

    def on_item_changed(self, item):
        """Реакция на изменение элемента (например, установку галочки)."""
        self.update_counter()

    def update_counter(self):
        """Обновляет QLabel с количеством задач и выполненных задач."""
        total = self.task_list.count()
        done = 0

        for i in range(total):
            if self.task_list.item(i).checkState() == Qt.CheckState.Checked:
                done += 1

        self.label_count.setText(f"Количество задач: {total}")
        self.label_done.setText(f"Выполнено: {done}")
