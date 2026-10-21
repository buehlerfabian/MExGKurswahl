from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QSplitter

from .widgets import VariableTextPanel
from .wizard import CourseWizard


class MainWindow(QMainWindow):
    """Main application window with left info area and right wizard area."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MExG Kurswahl")
        self.resize(1100, 700)

        splitter = QSplitter(Qt.Orientation.Horizontal, self)

        self.info_panel = VariableTextPanel(self)
        self.info_panel.set_info_lines(
            [
                "Template info panel",
                "Use set_info_text() or set_info_lines() to update content.",
                "You can bind this panel to selection/validation state.",
            ]
        )

        self.wizard = CourseWizard(self)

        splitter.addWidget(self.info_panel)
        splitter.addWidget(self.wizard)
        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 3)
        splitter.setSizes([420, 680])

        self.setCentralWidget(splitter)
