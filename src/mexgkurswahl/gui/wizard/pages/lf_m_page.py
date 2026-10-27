from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QButtonGroup,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QRadioButton,
    QVBoxLayout,
    QWizardPage,
)


class MLFPage(QWizardPage):
    leaving = Signal()

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Leistungsfächer")
        self.setSubTitle("Mathematik als Leistungsfach?")

        layout = QVBoxLayout(self)

        label = QLabel(
            "<b>Soll Mathematik als Leistungsfach gewählt werden?</b><br><br>"
            "Die verschiedenen Kombinationsmöglichkeiten kannst du links unten sehen.<br>"
            "Beachte, dass ohne Mathe-LF weniger Auswahlmöglichkeit besteht.",
            self,
        )
        label.setTextFormat(Qt.RichText)  # make parsing explicit
        layout.addWidget(label)

        self.radio_group = QButtonGroup(self)
        self.radio_with_math = QRadioButton("Mit Mathe-LF")
        self.radio_without_math = QRadioButton("Ohne Mathe-LF")
        self.radio_group.addButton(self.radio_with_math)
        self.radio_group.addButton(self.radio_without_math)

        choice_box = QGroupBox("Auswahl")
        choice_box.setStyleSheet(
            """
            QGroupBox {
                border: 1px solid #b55;
                border-radius: 6px;
                margin-top: 8px;
                padding: 8px;
                font-weight: 600;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 4px;
                color: #933;
            }
            """
        )

        radio_layout = QHBoxLayout()
        radio_layout.addWidget(self.radio_with_math)
        radio_layout.addWidget(self.radio_without_math)
        choice_box.setLayout(radio_layout)
        layout.addWidget(choice_box)

        self.radio_with_math.setChecked(True)

    def validatePage(self):
        self.leaving.emit()
        return True

    def is_with_math(self):
        return self.radio_with_math.isChecked()
