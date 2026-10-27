from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class DualListWidget(QWidget):
    item_moved = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        # Create the two lists
        self.available_list = QListWidget()
        self.selected_list = QListWidget()

        # Allow multiple selection
        self.available_list.setSelectionMode(
            QAbstractItemView.SelectionMode.ExtendedSelection
        )
        self.selected_list.setSelectionMode(
            QAbstractItemView.SelectionMode.ExtendedSelection
        )

        # Create arrow buttons
        self.move_right_button = QPushButton("→")
        self.move_left_button = QPushButton("←")

        self.move_right_button.setFixedWidth(50)
        self.move_left_button.setFixedWidth(50)

        # Connect buttons to their actions
        self.move_right_button.clicked.connect(
            lambda: self.move_items(self.available_list, self.selected_list)
        )
        self.move_left_button.clicked.connect(
            lambda: self.move_items(self.selected_list, self.available_list)
        )

        # Layout for the arrow buttons
        button_layout = QVBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.move_right_button)
        button_layout.addWidget(self.move_left_button)
        button_layout.addStretch()

        # Layout for the complete widget
        layout = QHBoxLayout(self)

        left_layout = QVBoxLayout()
        left_layout.addWidget(QLabel("verfügbare Kurse"))
        left_layout.addWidget(self.available_list)

        right_layout = QVBoxLayout()
        right_layout.addWidget(QLabel("ausgewählte Kurse"))
        right_layout.addWidget(self.selected_list)

        layout.addLayout(left_layout, 1)
        layout.addLayout(button_layout)
        layout.addLayout(right_layout, 1)

    def move_items(self, source, target):
        # Move selected items from source to target
        for item in source.selectedItems():
            row = source.row(item)
            target.addItem(source.takeItem(row))
        self.item_moved.emit()

    def set_available_items(self, items):
        self.available_list.clear()
        self.available_list.addItems(items)

    def get_selected_items(self):
        return [
            self.selected_list.item(i).text() for i in range(self.selected_list.count())
        ]

    def clear_selected_items(self):
        self.selected_list.clear()
