from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow, QSplitter

from .wizard import CourseWizard


class MainWindow(QMainWindow):
    """Main application window with left info area and right wizard area."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MExG Kurswahl")
        self.resize(1100, 700)

        splitter = QSplitter(Qt.Orientation.Horizontal, self)

        self.info_panel = QWebEngineView(self)
        html_path = Path(__file__).resolve().parents[3] / "resources" / "kurswahl-tabellen.html"
        self.info_panel.setHtml(html_path.read_text(encoding="utf-8"))

        self.wizard = CourseWizard(self)

        splitter.addWidget(self.info_panel)
        splitter.addWidget(self.wizard)
        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 3)
        splitter.setSizes([420, 680])

        self.setCentralWidget(splitter)
