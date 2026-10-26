from __future__ import annotations

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWizardPage


class WelcomePage(QWizardPage):
    """Intro page template."""

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Leistungsfächer")
        self.setSubTitle(("Mathematik als Leistungsfach?"))

        layout = QVBoxLayout(self)
        layout.addWidget(
            QLabel(
                "Soll Mathematik als Leistungsfach gewählt werden?\n\n"
                "Mathematik als Leistungsfach:",
                self,
            )
        )
