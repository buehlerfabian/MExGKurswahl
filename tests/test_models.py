import pytest
from mexgkurswahl.models import StudentCourse, StudentSelection


def test_student_course_stores_given_values() -> None:
    course = StudentCourse(
        fach="Mathematik",
        aufgbereich="AB1",
        kursart="LF",
    )

    assert course.fach == "Mathematik"
    assert course.aufgbereich == "AB1"
    assert course.kursart == "LF"


def test_student_course_raises_for_invalid_aufgbereich() -> None:
    with pytest.raises((TypeError, ValueError), match="Aufgbereich"):
        StudentCourse(
            fach="Mathematik",
            aufgbereich="AB9",
            kursart="LF",
        )


def test_student_course_raises_for_invalid_kursart() -> None:
    with pytest.raises((TypeError, ValueError), match="Kursart"):
        StudentCourse(
            fach="Mathematik",
            aufgbereich="AB1",
            kursart="XYZ",
        )


def test_student_selection_subjects_returns_subject_and_type_pairs() -> None:
    courses = [
        StudentCourse("Mathematik", "AB1", "LF"),
        StudentCourse("Geschichte", "AB2", "BF"),
    ]
    selection = StudentSelection(courses)

    assert selection.subjects == [
        ("Mathematik", "LF"),
        ("Geschichte", "BF"),
    ]
