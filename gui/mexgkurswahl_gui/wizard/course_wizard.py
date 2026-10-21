from __future__ import annotations

from PySide6.QtWidgets import QWizard, QWidget

from .pages import SelectionPage, SummaryPage, WelcomePage


class CourseWizard(QWizard):
    """Right-side wizard container."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Kurswahl Assistent")
        self.setWizardStyle(QWizard.WizardStyle.ModernStyle)

        self.addPage(WelcomePage())
        self.addPage(SelectionPage())
        self.addPage(SummaryPage())
