from PySide6.QtCore import QObject, Slot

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

        self.main_window.update_student_selection(self.student_selection)

    @Slot()
    def on_lfm_page_leaving(self):
        self.student_selection = StudentSelection()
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
        for fach in self.main_window.wizard.lf_rest_page.get_lf_rest_selection():
            self.student_selection.add_course(
                next((f for f in LEISTUNGSFAECHER if f.fach == fach), None), exam="s"
            )
        self.main_window.wizard.bf1_page._update_page(self.main_window.wizard)
        self.main_window.update_student_selection(self.student_selection)
        self._update_checkpanel()

    @Slot()
    def on_bf1_page_leaving(self):
        self.student_selection.remove_bf_selection()

        bf1_selection = self.main_window.wizard.bf1_page.get_bf1_selection()
        self.student_selection.add_course(
            next((f for f in BASISFAECHER if f.fach == bf1_selection), None), exam="m"
        )
        self.main_window.update_student_selection(self.student_selection)
        self.main_window.wizard.bfwf_rest_page.update_page(self.main_window.wizard)
        self._update_checkpanel()

    @Slot()
    def on_bfwf_rest_page_update(self):
        print("Updating BFWF rest page")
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

        val = validator.check_anzahl_leistungsfaecher(self.student_selection)
        self.main_window.add_to_checkpanel(
            f"Anzahl Leistungsfächer: {val[1]} von 3", is_ok=val[0]
        )

        val = validator.check_mexg(self.student_selection)
        self.main_window.add_to_checkpanel(
            "MExG-Bedingung: mindestens zwei Leistungsfächer aus AB3 gewählt", is_ok=val
        )

        val = validator.check_lf_faecher(self.student_selection)
        self.main_window.add_to_checkpanel(
            "Zwei LF aus D, M, Fremdspr, Naturwiss gewählt", is_ok=val
        )

        val = validator.check_deutsch_mathe_pruefungsfach(self.student_selection)
        self.main_window.add_to_checkpanel(
            "Deutsch und Mathematik als Prüfungsfach gewählt", is_ok=val
        )

        val = validator.check_fremdspr_natw(self.student_selection)
        self.main_window.add_to_checkpanel(
            "mindestens 2 Fremdsprachen oder 2 Naturwissenschaften gewählt", is_ok=val
        )

        val = validator.check_fremdsprache(self.student_selection)
        self.main_window.add_to_checkpanel(
            "mindestens eine Fremdsprache gewählt", is_ok=val
        )

        val = validator.check_naturwiss(self.student_selection)
        self.main_window.add_to_checkpanel(
            "mindestens eine Naturwissenschaft gewählt", is_ok=val
        )

        val = validator.check_geschichte(self.student_selection)
        self.main_window.add_to_checkpanel("Geschichte gewählt", is_ok=val)

        val = validator.check_geographie(self.student_selection)
        self.main_window.add_to_checkpanel("Geographie gewählt", is_ok=val)

        val = validator.check_gk(self.student_selection)
        self.main_window.add_to_checkpanel("Gemeinschaftskunde gewählt", is_ok=val)

        val = validator.check_rel_eth(self.student_selection)
        self.main_window.add_to_checkpanel("Religion oder Ethik gewählt", is_ok=val)

        val = validator.check_bk_mu(self.student_selection)
        self.main_window.add_to_checkpanel("Bildende Kunst oder Musik gewählt", is_ok=val)

        val = validator.check_sport(self.student_selection)
        self.main_window.add_to_checkpanel("Sport gewählt", is_ok=val)

        val = validator.check_anzahl_kurse(self.student_selection)
        self.main_window.add_to_checkpanel(
            f"Mindestens 42 Kurse gewählt (aktuell: {val[1]})", is_ok=val[0]
        )

    def _create_dummy_student_selection(self):
        self.student_selection.add_course(
            next((f for f in LEISTUNGSFAECHER if f.fach == "Ph"), None), exam="s"
        )

        self.student_selection.add_course(
            next((f for f in LEISTUNGSFAECHER if f.fach == "Ch"), None), exam="s"
        )

        self.student_selection.add_course(
            next((f for f in LEISTUNGSFAECHER if f.fach == "D"), None), exam="s"
        )

        self.student_selection.add_course(
            next((f for f in BASISFAECHER if f.fach == "G"), None), exam="m"
        )

        self.student_selection.add_course(
            next((f for f in BASISFAECHER if f.fach == "D"), None)
        )

        self.student_selection.add_course(
            next((f for f in BASISFAECHER if f.fach == "Gk"), None)
        )
