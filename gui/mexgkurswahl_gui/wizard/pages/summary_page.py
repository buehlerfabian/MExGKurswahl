from __future__ import annotations

from PySide6.QtWidgets import QLabel, QTextEdit, QVBoxLayout, QWizardPage


class SummaryPage(QWizardPage):
    """Summary template page."""

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Zusammenfassung")
        self.setSubTitle("Template for presenting selected values and validation results.")

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Preview of selected data:", self))

        self.summary_output = QTextEdit(self)
        self.summary_output.setReadOnly(True)
        self.summary_output.setPlaceholderText(
            "Fill this area with a computed summary before finishing the wizard."
        )

        layout.addWidget(self.summary_output)
