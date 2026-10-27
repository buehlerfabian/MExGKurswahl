from PySide6.QtWidgets import QWidget, QWizard

from .pages import LFRestPage, MLFPage


class CourseWizard(QWizard):
    """Right-side wizard container."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Kurswahl Assistent")
        self.setWizardStyle(QWizard.WizardStyle.ModernStyle)
        self.setOptions(QWizard.WizardOption.NoCancelButton)

        self.mlf_page = MLFPage()
        self.addPage(self.mlf_page)

        self.lf_rest_page = LFRestPage(self)
        self.addPage(self.lf_rest_page)
