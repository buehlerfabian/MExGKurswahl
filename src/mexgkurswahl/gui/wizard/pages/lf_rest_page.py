from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QLabel,
    QVBoxLayout,
    QWizardPage,
)

from ....kursangebot import LEISTUNGSFAECHER


class LFRestPage(QWizardPage):
    leaving = Signal()

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Leistungsfächer")
        self.setSubTitle("weitere Leistungsfächer")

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
        self.lf1_combo = QComboBox()
        self.lf2_combo = QComboBox()
        self.lf3_combo = QComboBox()
        form_layout.addRow("1. LF:", self.lf1_combo)
        form_layout.addRow("2. LF:", self.lf2_combo)
        form_layout.addRow("3. LF:", self.lf3_combo)
        choice_box.setLayout(form_layout)
        layout.addWidget(choice_box)

        self.is_math = True
        self.set_math(self.is_math)
        # repopulate combos every time lf1_combo or lf2_combo are changed
        self.lf1_combo.currentIndexChanged.connect(lambda: self._populate_lf2_combo())
        self.lf2_combo.currentIndexChanged.connect(lambda: self._populate_lf3_combo())

    def validatePage(self):
        self.leaving.emit()
        return True

    def _populate_lf1_combo(self):
        self.lf1_combo.clear()
        if self.is_math:
            self.lf1_combo.addItem("M")
        else:
            self.lf1_combo.addItems(self._get_natwinf_list())

    def _populate_lf2_combo(self):
        self.lf2_combo.clear()
        self.lf2_combo.addItems(self._get_natwinf_list())

    def _populate_lf3_combo(self):
        self.lf3_combo.clear()
        if self.is_math:
            self.lf3_combo.addItems(self._get_lf3_list())
        else:
            self.lf3_combo.addItem("D")

    def set_math(self, with_math: bool):
        self.is_math = with_math
        if with_math:
            label_text = "Mathe-LF ist gewählt:<br>"
            label_text += "- Als 2. Leistungsfach musst du eine Naturwissenschaft oder Informatik wählen.<br>"
            label_text += "- Als 3. Leistungsfach hast du die Wahl zwischen D, FS, Natw/Inf, Gsw oder BK/SP/Mu"
        else:
            label_text = "Mathe-LF ist nicht gewählt:<br>"
            label_text += "- Als 1. Leistungsfach musst du eine Naturwissenschaft oder Informatik wählen.<br>"
            label_text += "- Als 2. Leistungsfach musst du eine weitere Naturwissenschaft oder Informatik wählen.<br>"
            label_text += "- Als 3. Leistungsfach musst du D wählen.<br>"
        self._populate_lf1_combo()
        self._populate_lf2_combo()
        self._populate_lf3_combo()
        self.infotext_label.setText(label_text)

    def _get_natwinf_list(self):
        natwinf_list = [
            c.fach
            for c in LEISTUNGSFAECHER
            if c.fach in ["Bio", "Ch", "Ph", "Inf"] and c.kursart == "LF"
        ]
        # remove the item that is selected in lf1_combo
        natwinf_list = [
            fach for fach in natwinf_list if fach != self.lf1_combo.currentText()
        ]
        return natwinf_list

    def _get_lf3_list(self):
        lf3_list = [
            c.fach
            for c in LEISTUNGSFAECHER
            if c.fach in ["D", "E", "F", "L", "S"] and c.kursart == "LF"
        ]
        lf3_list += [
            c.fach
            for c in LEISTUNGSFAECHER
            if c.fach in ["Bio", "Ch", "Ph", "Inf"] and c.kursart == "LF"
        ]
        lf3_list += [
            c.fach
            for c in LEISTUNGSFAECHER
            if c.fach in ["G", "Gk", "Geo", "RelK", "RelEv", "Eth"] and c.kursart == "LF"
        ]
        lf3_list += [
            c.fach
            for c in LEISTUNGSFAECHER
            if c.fach in ["BK", "Mu", "Sp"] and c.kursart == "LF"
        ]
        # remove the item that is selected in lf2_combo
        lf3_list = [fach for fach in lf3_list if fach != self.lf2_combo.currentText()]
        return lf3_list

    def get_lf_rest_selection(self):
        return [
            self.lf1_combo.currentText(),
            self.lf2_combo.currentText(),
            self.lf3_combo.currentText(),
        ]
