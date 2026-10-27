from dataclasses import dataclass, field

from .constants import ABEREICHE, KURSART


@dataclass
class StudentCourse:
    """Ein einzelner von einem Schüler gewählter Kurs."""

    fach: str
    aufgbereich: str
    kursart: str
    kurszahl: int
    stdzahl: tuple[int, int, int, int]

    def __post_init__(self):
        if self.aufgbereich not in ABEREICHE:
            raise ValueError(f"Ungültiger Aufgbereich: {self.aufgbereich}")
        if self.kursart not in KURSART:
            raise ValueError(f"Ungültige Kursart: {self.kursart}")
        if not isinstance(self.kurszahl, int) or self.kurszahl <= 0:
            raise ValueError(f"Ungültige Kurszahl: {self.kurszahl}")
        if not isinstance(self.stdzahl, tuple) or any(s < 0 for s in self.stdzahl):
            raise ValueError(f"Ungültige Stundenzahl: {self.stdzahl}")


@dataclass
class StudentSelection:
    """Die Auswahl eines Schülers als Sammlung von Kursen mit Kursanzahl."""

    courses: list[tuple[StudentCourse, int, str]] = field(default_factory=list)

    def __init__(self, courses=None):
        if courses is None:
            self.courses = []
        else:
            self.courses = list(courses)

    def add_course(self, course, count=None, exam=None):
        if isinstance(course, StudentCourse):
            if count is None:
                count = course.kurszahl
            self.courses.append((course, count, exam))

    @property
    def subjects(self):
        return [
            (course.fach, course.kursart, count, exam)
            for course, count, exam in self.courses
        ]

    def remove_bf_selection(self):
        self.courses = [
            (course, count, exam) for course, count, exam in self.courses if exam == "s"
        ]
