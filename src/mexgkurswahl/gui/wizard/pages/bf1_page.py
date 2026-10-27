from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QLabel,
    QVBoxLayout,
    QWizardPage,
)

from ....kursangebot import BASISFAECHER


class BF1Page(QWizardPage):
    leaving = Signal()

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Basisfächer")
        self.setSubTitle("1. Basis-Prüfungsfach")

        layout = QVBoxLayout(self)

        self.infotext_label = QLabel("", self)
        self.infotext_label.setTextFormat(Qt.RichText)  # make parsing explicit
        layout.addWidget(self.infotext_label)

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

        form_layout = QFormLayout()
        self.bf1_combo = QComboBox()
        form_layout.addRow("1. BF:", self.bf1_combo)
        choice_box.setLayout(form_layout)
        layout.addWidget(choice_box)
        self.bf1_combo.currentIndexChanged.connect(
            lambda: parent.bfwf_rest_page.dual_list_widget.clear_selected_items()
        )

    def validatePage(self):
        self.leaving.emit()
        return True

    def _update_page(self, parent):
        lf_selection = parent.lf_rest_page.get_lf_rest_selection()
        if lf_selection[0] == "M":
            if lf_selection[2] == "D":
                label_text = f"Du hast M, {lf_selection[1]} und D als LF gewählt.<br>"
                label_text += "Damit musst du als 1. Basis-Prüfungsfach eine Gesellschaftswissenschaft wählen."
                self.infotext_label.setText(label_text)
                self.bf1_combo.clear()
                self.bf1_combo.addItems(
                    [
                        f.fach
                        for f in BASISFAECHER
                        if f.aufgbereich == "AB2" and f.fach != "W/T"
                    ]
                )
            else:
                label_text = f"Du hast M, {lf_selection[1]} und {lf_selection[2]} als LF gewählt.<br>"
                label_text += "Damit musst du als 1. Basis-Prüfungsfach Deutsch wählen."
                self.infotext_label.setText(label_text)
                self.bf1_combo.clear()
                self.bf1_combo.addItem("D")
        else:
            label_text = f"Du hast {lf_selection[0]}, {lf_selection[1]} und {lf_selection[2]} als LF gewählt.<br>"
            label_text += "Damit musst du als 1. Basis-Prüfungsfach Mathe wählen."
            self.infotext_label.setText(label_text)
            self.bf1_combo.clear()
            self.bf1_combo.addItem("M")

    def get_bf1_selection(self):
        return [self.bf1_combo.currentText()]
