from PySide6.QtWidgets import QWidget, QWizard

from .pages import BF1Page, BFWFRestPage, LFRestPage, MLFPage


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

        self.bf1_page = BF1Page(self)
        self.addPage(self.bf1_page)

        self.bfwf_rest_page = BFWFRestPage(self)
        self.addPage(self.bfwf_rest_page)
