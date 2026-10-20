from .models import ValidationResult


def _course_matches(course, constraint):
    subject = str(constraint.get("subject", "")).strip()
    if not subject or course.subject != subject:
        return False

    required_level = constraint.get("level")
    if required_level is None:
        return True

    return course.level.upper() == str(required_level).upper()


def _selection_has_course(selection, constraint):
    return any(_course_matches(course, constraint) for course in selection.courses)


def _describe_constraint(constraint):
    subject = str(constraint.get("subject", "")).strip()
    level = constraint.get("level")
    if level is None:
        return subject

    return f"{subject} ({str(level).upper()})"


def _validate_conditional_rule(rule, selection, index):
    errors = []

    condition = rule.get("when")
    if not isinstance(condition, dict) or not str(condition.get("subject", "")).strip():
        errors.append(
            f"Die Regelkonfiguration für bedingte Regel #{index + 1} ist ungültig: "
            "'when.subject' fehlt."
        )
        return errors

    if not _selection_has_course(selection, condition):
        return errors

    message = str(rule.get("message", "")).strip()
    rule_id = str(rule.get("id", "")).strip() or f"Regel #{index + 1}"
    condition_text = _describe_constraint(condition)

    for forbidden in rule.get("forbid", []):
        if not isinstance(forbidden, dict) or not str(
            forbidden.get("subject", "")
        ).strip():
            errors.append(
                f"Die Regelkonfiguration für '{rule_id}' ist ungültig: "
                "Ein 'forbid'-Eintrag ohne 'subject' wurde gefunden."
            )
            continue

        if _selection_has_course(selection, forbidden):
            errors.append(
                message
                or f"Wenn {condition_text} gewählt wurde, darf "
                f"{_describe_constraint(forbidden)} nicht gewählt werden."
            )

    require_all = rule.get("require_all", [])
    for required in require_all:
        if not isinstance(required, dict) or not str(required.get("subject", "")).strip():
            errors.append(
                f"Die Regelkonfiguration für '{rule_id}' ist ungültig: "
                "Ein 'require_all'-Eintrag ohne 'subject' wurde gefunden."
            )
            continue

        if not _selection_has_course(selection, required):
            errors.append(
                message
                or f"Wenn {condition_text} gewählt wurde, muss "
                f"{_describe_constraint(required)} gewählt werden."
            )

    require_any = rule.get("require_any", [])
    if require_any:
        valid_require_any_constraints = []
        for required in require_any:
            if (
                isinstance(required, dict)
                and str(required.get("subject", "")).strip()
            ):
                valid_require_any_constraints.append(required)
            else:
                errors.append(
                    f"Die Regelkonfiguration für '{rule_id}' ist ungültig: "
                    "Ein 'require_any'-Eintrag ohne 'subject' wurde gefunden."
                )

        if valid_require_any_constraints and not any(
            _selection_has_course(selection, required)
            for required in valid_require_any_constraints
        ):
            required_text = " oder ".join(
                _describe_constraint(required)
                for required in valid_require_any_constraints
            )
            errors.append(
                message
                or f"Wenn {condition_text} gewählt wurde, muss "
                f"{required_text} gewählt werden."
            )

    return errors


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

    conditional_rules = rules.get("conditional_rules", [])
    for index, rule in enumerate(conditional_rules):
        if not isinstance(rule, dict):
            errors.append(
                f"Die Regelkonfiguration für bedingte Regel #{index + 1} ist ungültig."
            )
            continue
        errors.extend(_validate_conditional_rule(rule, selection, index))

    return ValidationResult(is_valid=not errors, errors=errors, warnings=warnings)
