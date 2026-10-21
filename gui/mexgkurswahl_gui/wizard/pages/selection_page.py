from __future__ import annotations

from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFormLayout,
    QGroupBox,
    QVBoxLayout,
    QWizardPage,
)


class SelectionPage(QWizardPage):
    """Selection template page."""

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Auswahl")
        self.setSubTitle("Template for collecting course or profile choices.")

        layout = QVBoxLayout(self)

        group = QGroupBox("Example Selection Controls", self)
        form = QFormLayout(group)

        self.profile_box = QComboBox(group)
        self.profile_box.addItems(["Template A", "Template B", "Template C"])

        self.advanced_mode = QCheckBox("Enable advanced mode", group)

        form.addRow("Profile:", self.profile_box)
        form.addRow("Options:", self.advanced_mode)

        layout.addWidget(group)
