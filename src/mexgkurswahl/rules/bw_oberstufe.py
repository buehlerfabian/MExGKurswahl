"""Regeldefinitionen für Baden-Württemberg (gymnasiale Oberstufe)."""

RULES = {
    "name": "Baden-Württemberg: gymnasiale Oberstufe",
    "valid_levels": ["LK", "GK"],
    "minimum_courses": 6,
    "minimum_lk_count": 2,
    "maximum_lk_count": 3,
    "required_lk_subjects": ["Deutsch", "Mathematik"],
    "mandatory_subjects": [
        "Deutsch",
        "Mathematik",
        "Englisch",
        "Geschichte",
        "Religion",
    ],
    "conditional_rules": [
        {
            "id": "mathematik-lk-kein-physik-lk",
            "when": {"subject": "Mathematik", "level": "LK"},
            "forbid": [{"subject": "Physik", "level": "LK"}],
            "message": (
                "Wenn Mathematik als LK gewählt wurde, darf Physik nicht ebenfalls "
                "als LK gewählt werden."
            ),
        },
        {
            "id": "mathematik-lk-braucht-deutsch-oder-englisch-gk",
            "when": {"subject": "Mathematik", "level": "LK"},
            "require_any": [
                {"subject": "Deutsch", "level": "GK"},
                {"subject": "Englisch", "level": "GK"},
            ],
            "message": (
                "Wenn Mathematik als LK gewählt wurde, muss Deutsch oder Englisch "
                "als GK gewählt werden."
            ),
        },
    ],
}
