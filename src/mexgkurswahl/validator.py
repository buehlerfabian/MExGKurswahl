from .models import ValidationResult


def validate_selection(selection, rules):
    """Prüft die formale Korrektheit einer Schülerauswahl anhand externer Regeln."""

    errors = []
    warnings = []

    if not selection.courses:
        return ValidationResult(
            is_valid=False, errors=["Es wurde keine Kurswahl angegeben."], warnings=[]
        )

    allowed_levels = {
        str(level).upper() for level in rules.get("valid_levels", ["LK", "GK"])
    }
    seen_subjects = set()

    for course in selection.courses:
        if course.subject in seen_subjects:
            errors.append(f"Das Fach '{course.subject}' darf nur einmal gewählt werden.")
        seen_subjects.add(course.subject)

        if course.level.upper() not in allowed_levels:
            errors.append(
                f"Das Fach '{course.subject}' hat ein ungültiges Niveau '{course.level}'. "
                f"Erlaubt sind: {', '.join(sorted(allowed_levels))}."
            )

    lks = [course for course in selection.courses if course.level.upper() == "LK"]
    minimum_lk_count = int(rules.get("minimum_lk_count", 0))
    maximum_lk_count = int(rules.get("maximum_lk_count", 9999))

    if len(lks) < minimum_lk_count:
        errors.append(
            f"Es müssen mindestens {minimum_lk_count} Leistungskurse gewählt werden."
        )
    if len(lks) > maximum_lk_count:
        errors.append(
            f"Es dürfen höchstens {maximum_lk_count} Leistungskurse gewählt werden."
        )

    required_lk_subjects = rules.get("required_lk_subjects", [])
    for subject in required_lk_subjects:
        if not any(
            course.subject == subject and course.level.upper() == "LK"
            for course in selection.courses
        ):
            errors.append(f"Für '{subject}' muss ein Leistungskurs gewählt werden.")

    minimum_courses = int(rules.get("minimum_courses", 0))
    if len(selection.courses) < minimum_courses:
        errors.append(f"Es müssen mindestens {minimum_courses} Kurse gewählt werden.")

    return ValidationResult(is_valid=not errors, errors=errors, warnings=warnings)
