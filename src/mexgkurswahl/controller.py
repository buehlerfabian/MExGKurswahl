import csv

from PySide6.QtCore import QObject, Slot
from PySide6.QtGui import QTextDocument
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtWidgets import (
    QDialog,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)

from . import validator
from .kursangebot import BASISFAECHER, LEISTUNGSFAECHER, WAHLFAECHER
from .models import StudentSelection


class MainController(QObject):
    def __init__(self, main_window):
        self.main_window = main_window
        self.student_selection = StudentSelection()

        self._update_checkpanel()

        self.main_window.wizard.mlf_page.leaving.connect(self.on_lfm_page_leaving)
        self.main_window.wizard.lf_rest_page.leaving.connect(self.on_lf_rest_page_leaving)
        self.main_window.wizard.bf1_page.leaving.connect(self.on_bf1_page_leaving)
        self.main_window.wizard.bfwf_rest_page.leaving.connect(
            self.on_bfwf_rest_page_update
        )
        self.main_window.wizard.bfwf_rest_page.dual_list_widget.item_moved.connect(
            self.on_bfwf_rest_page_update
        )
        self.main_window.wizard.finished.connect(self.on_wizard_finished)

        self.main_window.update_student_selection(self.student_selection)

    def _add_wt(self):
        self.student_selection.add_course(
            next((f for f in BASISFAECHER if f.fach == "W/T"), None)
        )

    @Slot()
    def on_wizard_finished(self):
        dialog = QDialog(self.main_window)
        dialog.setWindowTitle("Speichern und Drucken")
        layout = QVBoxLayout()
        # add input field for student name
        layout.addWidget(QLabel("Name:"))
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Vorname Nachname")
        layout.addWidget(self.name_input)
        save_button = QPushButton("Speichern")
        pdf_button = QPushButton("PDF erzeugen")
        horizontal_layout = QHBoxLayout()
        horizontal_layout.addWidget(save_button)
        horizontal_layout.addWidget(pdf_button)
        layout.addLayout(horizontal_layout)
        dialog.setLayout(layout)

        save_button.clicked.connect(
            lambda: self.on_save_clicked("".join(self.name_input.text().split()))
        )

        pdf_button.clicked.connect(
            lambda: self.on_pdf_clicked(self.name_input.text().strip())
        )

        close_button = QPushButton("Beenden")
        layout.addWidget(close_button)
        close_button.clicked.connect(self.main_window.close)

        dialog.exec()
        self.main_window.close()

    @Slot()
    def on_pdf_clicked(self, student_name):
        if not student_name:
            file_name_proposed = ""
        else:
            file_name_proposed = "".join(student_name.split())

        file_name, _ = QFileDialog.getSaveFileName(
            self.main_window,
            "Speichern unter",
            "Kurswahl-" + file_name_proposed,
            "PDF Files (*.pdf)",
        )
        # remove possible wrong suffix and add .pdf
        if file_name and not file_name.endswith(".pdf"):
            file_name = file_name.rsplit(".", 1)[0] + ".pdf"

        if file_name:
            document = QTextDocument()
            html_content = self.main_window.get_table_html(
                print_version=True, student_name=student_name
            )
            document.setHtml(html_content)

            printer = QPrinter(QPrinter.ScreenResolution)
            printer.setOutputFormat(QPrinter.PdfFormat)
            printer.setOutputFileName(file_name)

            document.print_(printer)

    @Slot(str)
    def on_save_clicked(self, file_name_proposed):
        if not file_name_proposed:
            file_name_proposed = ""
        file_name, _ = QFileDialog.getSaveFileName(
            self.main_window,
            "Speichern unter",
            "Kurswahl-" + file_name_proposed,
            "CSV Files (*.csv)",
        )
        # remove possible wrong suffix and add .csv
        if file_name and not file_name.endswith(".csv"):
            file_name = file_name.rsplit(".", 1)[0] + ".csv"

        if file_name:
            # export student selection to CSV
            with open(file_name, "w", newline="") as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(
                    ["Fach", "Kursart", "J1.1", "J1.2", "J2.1", "J2.2", "Prüfungsart"]
                )
                for course in self.student_selection.courses:
                    writer.writerow(
                        [
                            course[0].fach,
                            course[0].kursart,
                            course[0].stdzahl[0],
                            course[0].stdzahl[1],
                            course[0].stdzahl[2],
                            course[0].stdzahl[3],
                            course[2],
                        ]
                    )

    @Slot()
    def on_lfm_page_leaving(self):
        self.student_selection = StudentSelection()
        self._add_wt()
        if self.main_window.wizard.mlf_page.is_with_math():
            self.student_selection.add_course(
                next((f for f in LEISTUNGSFAECHER if f.fach == "M"), None), exam="s"
            )
            self.main_window.wizard.lf_rest_page.set_math(True)
        else:
            self.main_window.wizard.lf_rest_page.set_math(False)
        self.main_window.update_student_selection(self.student_selection)
        self._update_checkpanel()

    @Slot()
    def on_lf_rest_page_leaving(self):
        self.student_selection = StudentSelection()
        self._add_wt()
        for fach in self.main_window.wizard.lf_rest_page.get_lf_rest_selection():
            self.student_selection.add_course(
                next((f for f in LEISTUNGSFAECHER if f.fach == fach), None), exam="s"
            )
        self.main_window.wizard.bfwf_rest_page.dual_list_widget.clear_selected_items()
        self.main_window.wizard.bf1_page._update_page(self.main_window.wizard)
        self.main_window.update_student_selection(self.student_selection)
        self._update_checkpanel()

    @Slot()
    def on_bf1_page_leaving(self):
        self.student_selection.remove_bf_selection()
        self._add_wt()

        bf1_selection = self.main_window.wizard.bf1_page.get_bf1_selection()
        self.student_selection.add_course(
            next((f for f in BASISFAECHER if f.fach in bf1_selection), None), exam="m"
        )
        self.main_window.update_student_selection(self.student_selection)
        self.main_window.wizard.bfwf_rest_page.update_page(self.main_window.wizard)
        self._update_checkpanel()

    @Slot()
    def on_bfwf_rest_page_update(self):
        self.on_bf1_page_leaving()
        bfwf_selection = self.main_window.wizard.bfwf_rest_page.get_bfwf_selection()
        for f in BASISFAECHER:
            if f.fach in bfwf_selection:
                self.student_selection.add_course(f)
        for f in WAHLFAECHER:
            if f.fach in bfwf_selection:
                self.student_selection.add_course(f)
        self.main_window.update_student_selection(self.student_selection)
        self._update_checkpanel()

    def _update_checkpanel(self):
        self.main_window.clear_checkpanel()

        val1 = validator.check_anzahl_leistungsfaecher(self.student_selection)
        self.main_window.add_to_checkpanel(
            f"Anzahl Leistungsfächer: {val1[1]} von 3", is_ok=val1[0]
        )

        val2 = validator.check_mexg(self.student_selection)
        self.main_window.add_to_checkpanel(
            "MExG-Bedingung: mindestens zwei Leistungsfächer aus AB3 gewählt", is_ok=val2
        )

        val3 = validator.check_lf_faecher(self.student_selection)
        self.main_window.add_to_checkpanel(
            "Zwei LF aus D, M, Fremdspr, Naturwiss gewählt", is_ok=val3
        )

        val4 = validator.check_deutsch_mathe_pruefungsfach(self.student_selection)
        self.main_window.add_to_checkpanel(
            "Deutsch und Mathematik als Prüfungsfach gewählt", is_ok=val4
        )

        val5 = validator.check_fremdspr_natw(self.student_selection)
        self.main_window.add_to_checkpanel(
            "mindestens 2 Fremdsprachen oder 2 Naturwissenschaften gewählt", is_ok=val5
        )

        val6 = validator.check_fremdsprache(self.student_selection)
        self.main_window.add_to_checkpanel(
            "mindestens eine Fremdsprache gewählt", is_ok=val6
        )

        val7 = validator.check_naturwiss(self.student_selection)
        self.main_window.add_to_checkpanel(
            "mindestens eine Naturwissenschaft gewählt", is_ok=val7
        )

        val8 = validator.check_geschichte(self.student_selection)
        self.main_window.add_to_checkpanel("Geschichte gewählt", is_ok=val8)

        val9 = validator.check_geographie(self.student_selection)
        self.main_window.add_to_checkpanel("Geographie gewählt", is_ok=val9)

        val10 = validator.check_gk(self.student_selection)
        self.main_window.add_to_checkpanel("Gemeinschaftskunde gewählt", is_ok=val10)

        val11 = validator.check_rel_eth(self.student_selection)
        self.main_window.add_to_checkpanel("Religion oder Ethik gewählt", is_ok=val11)

        val12 = validator.check_bk_mu(self.student_selection)
        self.main_window.add_to_checkpanel("Bildende Kunst oder Musik gewählt", is_ok=val12)

        val13 = validator.check_sport(self.student_selection)
        self.main_window.add_to_checkpanel("Sport gewählt", is_ok=val13)

        val14 = validator.check_anzahl_kurse(self.student_selection)
        self.main_window.add_to_checkpanel(
            f"Mindestens 42 Kurse gewählt (aktuell: {val14[1]})", is_ok=val14[0]
        )

        val15 = validator.check_average_semester_course(self.student_selection)
        self.main_window.add_to_checkpanel(
            "Im Durchschnitt mindestens 31 Kurse pro Halbjahr belegt", is_ok=val15
        )

        if all(
            [
                val1,
                val2,
                val3,
                val4,
                val5,
                val6,
                val7,
                val8,
                val9,
                val10,
                val11,
                val12,
                val13,
                val14[0],
                val15,
            ]
        ):
            self.main_window.wizard.bfwf_rest_page.is_complete = True
            self.main_window.wizard.bfwf_rest_page.completeChanged.emit()
        else:
            self.main_window.wizard.bfwf_rest_page.is_complete = False
            self.main_window.wizard.bfwf_rest_page.completeChanged.emit()
