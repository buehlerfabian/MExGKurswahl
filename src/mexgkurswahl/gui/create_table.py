from __future__ import annotations

from html import escape
from typing import Mapping, Sequence

EXAM_ROW_MARKERS: tuple[str, ...] = ("(L)", "(L)", "(L)", "(B)", "(B)")

DEFAULT_EXAM_SUBJECTS: tuple[str, ...] = (
    "Deutsch",
    "Physik",
    "Sport",
    "Mathematik",
    "Geschichte",
)

DEFAULT_MAIN_SUBJECTS: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "AF I",
        (
            "Deutsch",
            "Englisch",
            "Französisch",
            "Latein",
            "Griechisch",
            "Russisch",
            "Spanisch",
            "Italienisch",
            "Portugiesisch",
            "Bildende Kunst",
            "Musik",
            "Literatur und Theater",
        ),
    ),
    (
        "AF II",
        (
            "Geschichte",
            "Geographie",
            "Gemeinschaftskunde",
            "Religionslehre",
            "Ethik",
            "Wirtschaft",
        ),
    ),
    ("AF III", ("Mathematik", "Biologie", "Chemie", "Physik", "NwT")),
    ("", ("Sport",)),
    ("AF*", ("Besondere Lernleistung",)),
    (
        "Wahlb.",
        (
            "Astronomie",
            "Literatur",
            "Philosophie",
            "Psychologie",
            "Vertiefungskurs Mathematik",
            "Vertiefungskurs Sprache",
        ),
    ),
)


HTML_TEMPLATE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kurswahlbogen – Tabellen</title>
  <style>
    @page { size: A4 landscape; margin: 11mm; }
    * { box-sizing: border-box; }
    body { margin: 0; color: #111; background: #fff; font: 10px/1.15 Arial, Helvetica, sans-serif; }
    main { width: 100%; }
    table { border-collapse: collapse; table-layout: fixed; }
    .exam { width: 28%; margin-bottom: 8mm; font-size: 10px; }
    th, td { border: 1px solid #222; padding: 3px 4px; vertical-align: middle; }
    .exam caption { caption-side: top; text-align: left; font-weight: 700; padding: 0 0 3px; }
    .exam th { text-align: left; font-weight: 400; }
    .exam .mark { width: 20%; text-align: center; }
    .exam .subject { width: 80%; }
    .main { width: 100%; font-size: 8px; }
    .main th { font-weight: 600; text-align: center; }
    .main td { text-align: center; height: 17px; }
    .main .left { text-align: left; }
    .main .field { width: 14%; }
    .main .subject { width: 34%; }
    .main .term { width: 13%; }
    .field-name { font-weight: 600; }
    .subtle { font-size: 7px; }
    @media screen { body { padding: 14mm; } main { max-width: 270mm; margin: auto; } }
  </style>
</head>
<body>
<main>
  <table class="exam" aria-label="Prüfungsfächer">
    <caption>Prüfungsfächer</caption>
    <colgroup><col class="mark"><col class="subject"></colgroup>
    <tbody>
      {{EXAM_ROWS}}
    </tbody>
  </table>

  <table class="main" aria-label="Aufgabenfelder und Kursbelegung">
    <colgroup>
      <col class="field"><col class="subject">
      <col class="term"><col class="term"><col class="term"><col class="term">
    </colgroup>
    <thead>
      <tr>
        <th rowspan="2"></th>
        <th rowspan="2">Fächer</th>
        <th colspan="4">Wochenstunden in den Kursen</th>
      </tr>
      <tr><th>J1.1</th><th>J1.2</th><th>J2.1</th><th>J2.2</th></tr>
    </thead>
    <tbody>
      {{MAIN_ROWS}}
    </tbody>
  </table>
</main>
</body>
</html>
"""


def create_table_html(
    exam_subjects: Sequence[str],
    main_subjects_by_category: Mapping[str, Sequence[str]],
) -> str:
    """Create the full table HTML with dynamic exam and subject rows."""
    exam_rows = _render_exam_rows(exam_subjects)
    main_rows = _render_main_rows(main_subjects_by_category)
    return HTML_TEMPLATE.replace("{{EXAM_ROWS}}", exam_rows).replace(
        "{{MAIN_ROWS}}", main_rows
    )


def create_default_table_html() -> str:
    """Create full table HTML with built-in default subjects."""
    return create_table_html(
        exam_subjects=DEFAULT_EXAM_SUBJECTS,
        main_subjects_by_category={
            label: list(subjects) for label, subjects in DEFAULT_MAIN_SUBJECTS
        },
    )


def _render_exam_rows(exam_subjects: Sequence[str]) -> str:
    if len(exam_subjects) != len(EXAM_ROW_MARKERS):
        raise ValueError(
            f"Expected {len(EXAM_ROW_MARKERS)} exam subjects, got {len(exam_subjects)}"
        )

    rows = [
        f"      <tr><td>{marker}</td><th>{escape(subject)}</th></tr>"
        for marker, subject in zip(EXAM_ROW_MARKERS, exam_subjects)
    ]
    return "\n".join(rows)


def _render_main_rows(main_subjects_by_category: Mapping[str, Sequence[str]]) -> str:
    rows: list[str] = []
    for category, subjects in main_subjects_by_category.items():
        if not subjects:
            continue

        first_subject, *rest = subjects
        rows.append(
            "      <tr>"
            f'<td rowspan="{len(subjects)}" class="field-name">{escape(category)}</td>'
            f'<td class="left">{escape(first_subject)}</td><td></td><td></td><td></td><td></td>'
            "</tr>"
        )
        for subject in rest:
            rows.append(
                f'      <tr><td class="left">{escape(subject)}</td><td></td><td></td><td></td><td></td></tr>'
            )

    if not rows:
        rows.append(
            '      <tr><td class="field-name"></td><td class="left"></td><td></td><td></td><td></td><td></td></tr>'
        )
    return "\n".join(rows)
