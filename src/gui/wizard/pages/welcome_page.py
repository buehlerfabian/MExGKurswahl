from __future__ import annotations

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWizardPage


class WelcomePage(QWizardPage):
    """Intro page template."""

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Willkommen")
        self.setSubTitle("Template page for an introduction or instructions.")

        layout = QVBoxLayout(self)
        layout.addWidget(
            QLabel(
                "This page is a template. Replace this text with intro instructions "
                "for users before they start the selection flow.",
                self,
            )
        )
