from .constants import FREMDSPRACHEN, NATURWISSENSCHAFTEN
from .models import StudentSelection


def check_anzahl_leistungsfaecher(student_selection: StudentSelection):
    """Es müssen genau 3 LF gewählt sein."""
    leistungsfaecher = [
        course[0] for course in student_selection.courses if course[0].kursart == "LF"
    ]
    return (len(leistungsfaecher) == 3, len(leistungsfaecher))


def check_deutsch_mathe_pruefungsfach(student_selection: StudentSelection):
    """Es muss sowohl Deutsch als auch Mathematik gewählt sein (als Prüfungsfach)."""
    liste_pruefungsfaecher = [
        course[0] for course in student_selection.courses if course[2]
    ]
    deutsch = any(course.fach == "D" for course in liste_pruefungsfaecher)
    mathe = any(course.fach == "M" for course in liste_pruefungsfaecher)
    return deutsch and mathe


def check_fremdspr_natw(student_selection: StudentSelection):
    """Entweder mindestens 2 Fremdsprachen oder mindestens 2 Naturwissenschaften."""
    fremdsprachen = [
        course for course in student_selection.courses if course[0].fach in FREMDSPRACHEN
    ]
    naturwissenschaften = [
        course
        for course in student_selection.courses
        if course[0].fach in NATURWISSENSCHAFTEN
    ]
    return len(fremdsprachen) >= 2 or len(naturwissenschaften) >= 2


def check_fremdsprache(student_selection: StudentSelection):
    """Es muss mindestens eine Fremdsprache gewählt sein."""
    fremdsprachen = [
        course for course in student_selection.courses if course[0].fach in FREMDSPRACHEN
    ]
    return len(fremdsprachen) >= 1


def check_naturwiss(student_selection: StudentSelection):
    """Es muss mindestens eine Naturwissenschaft gewählt sein."""
    naturwissenschaften = [
        course
        for course in student_selection.courses
        if course[0].fach in NATURWISSENSCHAFTEN
    ]
    return len(naturwissenschaften) >= 1


def check_geschichte(student_selection: StudentSelection):
    """Es muss Geschichte gewählt sein."""
    geschichte = any(course[0].fach == "G" for course in student_selection.courses)
    return geschichte


def check_geographie(student_selection: StudentSelection):
    """Es muss Geographie gewählt sein."""
    geographie = any(course[0].fach == "Geo" for course in student_selection.courses)
    return geographie


def check_gk(student_selection: StudentSelection):
    """Es muss Gemeinschaftskunde gewählt sein."""
    gk = any(course[0].fach == "Gk" for course in student_selection.courses)
    return gk


def check_rel_eth(student_selection: StudentSelection):
    """Es muss entweder Religion oder Ethik gewählt sein."""
    religion = any(course[0].fach == "Rel" for course in student_selection.courses)
    ethik = any(course[0].fach == "Eth" for course in student_selection.courses)
    return sum([religion, ethik]) == 1


def check_bk_mu(student_selection: StudentSelection):
    """Es muss Bildende Kunst oder Musik gewählt sein."""
    bk = any(course[0].fach == "BK" for course in student_selection.courses)
    mu = any(course[0].fach == "Mu" for course in student_selection.courses)
    return bk or mu


def check_sport(student_selection: StudentSelection):
    """Es muss Sport gewählt sein."""
    sport = any(course[0].fach == "Sp" for course in student_selection.courses)
    return sport


def check_mexg(student_selection: StudentSelection):
    """Es müssen mindestens zwei Leistungsfächer aus AB3 sein."""
    ab3_courses = [
        course
        for course in student_selection.courses
        if course[0].aufgbereich == "AB3" and course[0].kursart == "LF"
    ]
    return len(ab3_courses) >= 2


def check_lf_faecher(student_selection: StudentSelection):
    """Zwei LF müssen aus D, M, Fremdspr, Naturwiss sein."""
    relevant_courses = 0
    courses = [c for c in student_selection.courses if c[0].kursart == "LF"]
    fremdspr = [c for c in courses if c[0].fach in FREMDSPRACHEN]
    naturwiss = [c for c in courses if c[0].fach in NATURWISSENSCHAFTEN]
    if len(fremdspr) >= 1:
        relevant_courses += 1
    if len(naturwiss) >= 1:
        relevant_courses += 1
    for course in courses:
        if course[0].fach == "D":
            relevant_courses += 1
        if course[0].fach == "M":
            relevant_courses += 1
    return relevant_courses >= 2


def check_anzahl_kurse(student_selection: StudentSelection):
    """Es müssen mindestens 42 Kurse gewählt sein."""
    anz = 0
    for c in student_selection.courses:
        anz += c[0].kurszahl
    return (anz >= 42, anz)


def check_average_semester_course(student_selection: StudentSelection):
    """Es müssen im Durchschnitt mindestens 31 Kurse pro Halbjahr belegt sein."""
    j11_courses = sum(c[0].stdzahl[0] for c in student_selection.courses)
    j12_courses = sum(c[0].stdzahl[1] for c in student_selection.courses)
    j21_courses = sum(c[0].stdzahl[2] for c in student_selection.courses)
    j22_courses = sum(c[0].stdzahl[3] for c in student_selection.courses)
    average_courses = (j11_courses + j12_courses + j21_courses + j22_courses) / 4
    return average_courses >= 31
