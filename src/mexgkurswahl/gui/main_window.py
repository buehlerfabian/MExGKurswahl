from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow, QSplitter

from .create_table import create_table_html
from .wizard import CourseWizard


class MainWindow(QMainWindow):
    """Main application window with left info area and right wizard area."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MExG Kurswahl")
        self.resize(1100, 700)

        splitter = QSplitter(Qt.Orientation.Horizontal, self)

        self.info_panel = QWebEngineView(self)

        html = create_table_html(
            exam_subjects=[
                "Deutsch",
                "Physik",
                "Sport",
                "Mathematik",
                "Geschichte",
            ],
            main_subjects_by_category={
                "AF I": [
                    "Deutsch",
                    "Englisch",
                    "Französisch",
                    "Latein",
                    "Griechisch",
                    "Russisch",
                    "Spanisch",
                    "Italienisch",
                    "Portugiesisch",
                    "Bildende Kunst",
                    "Musik",
                    "Literatur und Theater",
                ],
                "AF II": [
                    "Geschichte",
                    "Geographie",
                    "Gemeinschaftskunde",
                    "Religionslehre",
                    "Ethik",
                    "Wirtschaft",
                ],
                "AF III": [
                    "Mathematik",
                    "Biologie",
                    "Chemie",
                    "Physik",
                    "NwT",
                ],
                "": ["Sport"],
                "AF*": ["Besondere Lernleistung"],
                "Wahlb.": [
                    "Astronomie",
                    "Literatur",
                    "Philosophie",
                    "Psychologie",
                    "Vertiefungskurs Mathematik",
                    "Vertiefungskurs Sprache",
                ],
            },
        )
        self.info_panel.setHtml(html)

        self.wizard = CourseWizard(self)

        splitter.addWidget(self.info_panel)
        splitter.addWidget(self.wizard)
        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 3)
        splitter.setSizes([420, 680])

        self.setCentralWidget(splitter)
