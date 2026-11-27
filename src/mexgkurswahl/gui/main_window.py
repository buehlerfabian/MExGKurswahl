from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow, QSplitter, QTextEdit

from ..models import StudentSelection
from .create_table import create_table_html
from .wizard import CourseWizard


class MainWindow(QMainWindow):
    """Main application window with left info area and right wizard area."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MExG Kurswahl")
        self.resize(1200, 800)

        vertical_splitter = QSplitter(Qt.Orientation.Horizontal, self)
        horizontal_splitter = QSplitter(Qt.Orientation.Vertical, self)

        self.info_panel = QWebEngineView(self)

        self.studentSelection = StudentSelection()

        self.info_panel.setHtml(self.get_table_html())

        self.wizard = CourseWizard(self)

        self.checkPanel = QTextEdit(self)
        self.checkPanel.setReadOnly(True)
        horizontal_splitter.addWidget(self.wizard)
        horizontal_splitter.addWidget(self.checkPanel)
        horizontal_splitter.setStretchFactor(0, 1)
        horizontal_splitter.setStretchFactor(1, 1)

        vertical_splitter.addWidget(self.info_panel)
        vertical_splitter.addWidget(horizontal_splitter)
        vertical_splitter.setStretchFactor(0, 1)
        vertical_splitter.setStretchFactor(1, 1)
        vertical_splitter.setSizes([420, 680])

        self.setCentralWidget(vertical_splitter)

    def get_table_html(self, print_version=False, student_name=""):
        lf_list = [
            (subject[0].fach,) + subject[0].stdzahl
            for subject in self.studentSelection.courses
            if subject[0].kursart == "LF"
        ]
        bf3_list = [
            (subject[0].fach,) + subject[0].stdzahl
            for subject in self.studentSelection.courses
            if subject[0].kursart == "BF" and 3 in subject[0].stdzahl
        ]
        bf2_list = [
            (subject[0].fach,) + subject[0].stdzahl
            for subject in self.studentSelection.courses
            if subject[0].kursart == "BF" and 2 in subject[0].stdzahl
        ]
        wf_list = [
            (subject[0].fach,) + subject[0].stdzahl
            for subject in self.studentSelection.courses
            if subject[0].kursart == "WF"
        ]
        exam_s_subjects = [
            subject[0].fach
            for subject in self.studentSelection.courses
            if subject[2] == "s"
        ]
        exam_m_subjects = [
            subject[0].fach
            for subject in self.studentSelection.courses
            if subject[2] == "m"
        ]

        if len(lf_list) < 3:
            lf_list.extend(["?"] * (3 - len(lf_list)))
        if not bf2_list:
            bf2_list = ["?"]
        if not bf3_list:
            bf3_list = ["?"]
        if not wf_list:
            wf_list = ["---"]
        if len(exam_s_subjects) < 3:
            exam_s_subjects.extend(["?"] * (3 - len(exam_s_subjects)))
        if len(exam_m_subjects) < 2:
            exam_m_subjects.extend(["?"] * (2 - len(exam_m_subjects)))

        html = create_table_html(
            exam_subjects=exam_s_subjects + exam_m_subjects,
            main_subjects_by_category={
                "LF": lf_list,
                "BF 3-st.": bf3_list,
                "BF 2-st.": bf2_list,
                "Wahlb.:": wf_list,
            },
            print_version=print_version,
            student_name=student_name,
        )
        return html

    def update_student_selection(self, student_selection):
        if not isinstance(student_selection, StudentSelection):
            raise TypeError("Expected a StudentSelection instance")
        self.studentSelection = student_selection
        self.info_panel.setHtml(self.get_table_html())

    def clear_checkpanel(self):
        self.checkPanel.clear()

    def add_to_checkpanel(self, text, is_ok=False):
        if is_ok:
            self.checkPanel.append(f"<span style='color: green;'>{text}</span>")
        else:
            self.checkPanel.append(f"<span style='color: red;'>{text}</span>")
