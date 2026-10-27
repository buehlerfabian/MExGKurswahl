from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QGroupBox,
    QLabel,
    QVBoxLayout,
    QWizardPage,
)

from ....gui.dual_list_widget import DualListWidget
from ....kursangebot import BASISFAECHER, WAHLFAECHER


class BFWFRestPage(QWizardPage):
    leaving = Signal()

    def __init__(self, parent: QWizardPage | None = None) -> None:
        super().__init__(parent)
        self.setTitle("Basisfächer")
        self.setSubTitle("weitere Basifächer")

        layout = QVBoxLayout(self)

        self.infotext_label = QLabel("", self)
        self.infotext_label.setTextFormat(Qt.RichText)  # make parsing explicit
        layout.addWidget(self.infotext_label)

        self.is_complete = False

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

        self.dual_list_widget = DualListWidget()
        choice_box.setLayout(QVBoxLayout())
        choice_box.layout().addWidget(self.dual_list_widget)
        layout.addWidget(choice_box)
        self.update_page(parent)

        self.dual_list_widget.item_moved.connect(lambda: self.update_page(parent))

    def isComplete(self):
        return self.is_complete

    def validatePage(self):
        self.leaving.emit()
        return True

    def update_page(self, parent):
        label_text = (
            "Wähle weitere Basis- und Wahlkurse, bis alle Bedingungen erfüllt (grün) sind."
        )
        self.infotext_label.setText(label_text)
        self.dual_list_widget.set_available_items(self._get_available_courses(parent))

    def _get_available_courses(self, parent):
        courses = [course.fach for course in BASISFAECHER]
        courses += [course.fach for course in WAHLFAECHER]

        courses = [
            course
            for course in courses
            if course not in parent.lf_rest_page.get_lf_rest_selection()
        ]

        courses = [
            course
            for course in courses
            if course not in parent.bf1_page.get_bf1_selection()
        ]

        # remove anything already selected in this page
        courses = [course for course in courses if course not in self.get_bfwf_selection()]

        # remove "Eth" if "Rel" is LF or BF or already selected in this page:
        if (
            "Rel" in parent.lf_rest_page.get_lf_rest_selection()
            or "Rel" in parent.bf1_page.get_bf1_selection()
            or "Rel" in self.get_bfwf_selection()
        ):
            courses = [course for course in courses if course != "Eth"]

        # remove "Rel" if "Eth" is LF or BF or already selected in this page:
        if (
            "Eth" in parent.lf_rest_page.get_lf_rest_selection()
            or "Eth" in parent.bf1_page.get_bf1_selection()
            or "Eth" in self.get_bfwf_selection()
        ):
            courses = [course for course in courses if course != "Rel"]

        # remove "W/T" as it is automatically selected
        courses = [course for course in courses if course != "W/T"]

        return courses

    def get_bfwf_selection(self):
        return self.dual_list_widget.get_selected_items()
