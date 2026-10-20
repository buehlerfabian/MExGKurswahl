from mexgkurswahl import StudentCourse, StudentSelection, load_rules, validate_selection


def test_valid_bw_selection():
    rules = load_rules("bw_oberstufe")
    courses = [
        StudentCourse("Deutsch", "LK"),
        StudentCourse("Mathematik", "LK"),
        StudentCourse("Englisch", "GK"),
        StudentCourse("Biologie", "GK"),
        StudentCourse("Geschichte", "GK"),
        StudentCourse("Kunst", "GK"),
        StudentCourse("Religion", "GK"),
    ]
    selection = StudentSelection(courses)

    result = validate_selection(selection, rules)

    assert result.is_valid
    assert not result.errors


def test_invalid_selection_missing_lk_or_required_subjects():
    rules = load_rules("bw_oberstufe")
    courses = [
        StudentCourse("Deutsch", "LK"),
        StudentCourse("Englisch", "GK"),
        StudentCourse("Biologie", "GK"),
        StudentCourse("Geschichte", "GK"),
        StudentCourse("Religion", "GK"),
    ]
    selection = StudentSelection(courses)

    result = validate_selection(selection, rules)

    assert not result.is_valid
    assert any("Leistungskurs" in error for error in result.errors)
