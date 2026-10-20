from dataclasses import dataclass, field


@dataclass
class StudentCourse:
    """Ein einzelner von einem Schüler gewählter Kurs."""

    subject: str
    level: str

    def __post_init__(self):
        self.subject = self.subject.strip()
        self.level = self.level.strip().upper()

        if not self.subject:
            raise ValueError("Das Fach darf nicht leer sein.")
        if not self.level:
            raise ValueError("Das Kursniveau darf nicht leer sein.")


@dataclass
class StudentSelection:
    """Die Auswahl eines Schülers als Sammlung von Kursen."""

    courses: list = field(default_factory=list)

    def __init__(self, courses):
        self.courses = list(courses)

    @property
    def subjects(self):
        return [course.subject for course in self.courses]


@dataclass
class ValidationResult:
    """Ergebnis der Prüflogik für eine Kurswahl."""

    is_valid: bool
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
