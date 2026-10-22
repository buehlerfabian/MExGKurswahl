from .constants import FREMDSPRACHEN, NATURWISSENSCHAFTEN
from .models import StudentCourse, StudentSelection


def check_anzahl_leistungsfaecher(student_selection: StudentSelection):
    """Es müssen genau 3 LF gewählt sein."""
    leistungsfaecher = [
        course for course in student_selection.courses if course.kursart == "LF"
    ]
    return len(leistungsfaecher) == 3


def check_deutsch_mathe_pruefungsfach(student_selection: StudentSelection):
    """Es muss sowohl Deutsch als auch Mathematik gewählt sein (als Prüfungsfach)."""
    deutsch = any(course.fach == "Deutsch" for course in student_selection.courses)
    mathe = any(course.fach == "Mathematik" for course in student_selection.courses)
    return deutsch and mathe


def check_fremdspr_natw(student_selection: StudentSelection):
    """Entweder mindestens 2 Fremdsprachen oder mindestens 2 Naturwissenschaften."""
    fremdsprachen = [
        course for course in student_selection.courses if course.fach in FREMDSPRACHEN
    ]
    naturwissenschaften = [
        course for course in student_selection.courses if course.fach in NATURWISSENSCHAFTEN
    ]
    return len(fremdsprachen) >= 2 or len(naturwissenschaften) >= 2


def check_fremdsprache(student_selection: StudentSelection):
    """Es muss mindestens eine Fremdsprache gewählt sein."""
    fremdsprachen = [
        course for course in student_selection.courses if course.fach in FREMDSPRACHEN
    ]
    return len(fremdsprachen) >= 1


def check_naturwiss(student_selection: StudentSelection):
    """Es muss mindestens eine Naturwissenschaft gewählt sein."""
    naturwissenschaften = [
        course for course in student_selection.courses if course.fach in NATURWISSENSCHAFTEN
    ]
    return len(naturwissenschaften) >= 1


def check_geschichte(student_selection: StudentSelection):
    """Es muss Geschichte gewählt sein."""
    geschichte = any(course.fach == "G" for course in student_selection.courses)
    return geschichte


def check_geographie(student_selection: StudentSelection):
    """Es muss Geographie gewählt sein."""
    geographie = any(course.fach == "Geo" for course in student_selection.courses)
    return geographie


def check_gk(student_selection: StudentSelection):
    """Es muss Gemeinschaftskunde gewählt sein."""
    gk = any(course.fach == "Gk" for course in student_selection.courses)
    return gk


def check_rel_eth(student_selection: StudentSelection):
    """Es muss entweder Religion oder Ethik gewählt sein."""
    religion_k = any(course.fach == "RelK" for course in student_selection.courses)
    religion_ev = any(course.fach == "RelEv" for course in student_selection.courses)
    ethik = any(course.fach == "Eth" for course in student_selection.courses)
    return sum([religion_k, religion_ev, ethik]) == 1


def check_bk_mu(student_selection: StudentSelection):
    """Es muss Bildende Kunst oder Musik gewählt sein."""
    bk = any(course.fach == "BK" for course in student_selection.courses)
    mu = any(course.fach == "Mu" for course in student_selection.courses)
    return bk or mu


def check_sport(student_selection: StudentSelection):
    """Es muss Sport gewählt sein."""
    sport = any(course.fach == "Sp" for course in student_selection.courses)
    return sport


def check_mexg(student_selection: StudentSelection):
    """Es müssen mindestens zwei Leistungsfächer aus AB3 sein."""
    ab3_courses = [
        course for course in student_selection.courses if course.aufgbereich == "AB3"
    ]
    return len(ab3_courses) >= 2
