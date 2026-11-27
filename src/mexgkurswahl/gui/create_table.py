from __future__ import annotations

from html import escape
from typing import Mapping, Sequence

EXAM_ROW_MARKERS: tuple[str, ...] = ("(L)", "(L)", "(L)", "(B)", "(B)")

HTML_TEMPLATE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kurswahlbogen – Tabellen</title>

  <style>
    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      color: #111;
      background: #fff;
      font: 11pt/1.15 Arial, Helvetica, sans-serif;
    }

    main {
      width: 100%;
      margin: 0;
      padding: 4mm;
    }

    table {
      border-collapse: collapse;
      table-layout: fixed;
    }

    .exam {
      width: 28%;
      margin-bottom: 4mm;
      font-size: 14px;
    }

    th,
    td {
      border: 1px solid #222;
      padding: 3px 4px;
      vertical-align: middle;
    }

    .exam caption {
      caption-side: top;
      text-align: left;
      font-weight: 700;
      padding: 0 0 3px;
    }

    .exam th {
      text-align: left;
      font-weight: 400;
    }

    .exam .mark {
      width: 20%;
      text-align: center;
    }

    .exam .subject {
      width: 80%;
    }

    .main {
      width: 100%;
      font-size: 12px;
    }

    .main th {
      font-weight: 600;
      text-align: center;
    }

    .main td {
      text-align: center;
      height: 17px;
    }

    .main .left {
      text-align: left;
    }

    /* Column widths add up to 100%. */
    .main .field {
      width: 14%;
    }

    .main .subject {
      width: 18%;
    }

    .main .term {
      width: 17%;
    }

    .field-name {
      font-weight: 600;
    }

    .subtle {
      font-size: 8px;
    }

    .total-row {
      height: 22px;
    }

    .total-row td,
    .total-row th {
      font-weight: 700;
    }

    .separator {
      margin: 6mm 0;
      border: 0;
      border-top: 1px solid #888;
    }

    .combinations {
      width: auto;
      margin: 3mm 0 5mm;
      border-collapse: separate;
      border-spacing: 8px 2px;
      text-align: left;
    }

    .combinations th,
    .combinations td {
      border: none;
      padding: 2px 4px;
      text-align: left;
      vertical-align: top;
    }

    .section-title {
      margin: 0;
      font-weight: 400;
      text-decoration: underline;
      font-size: 15px;
    }

    .print-header {
      margin: 0 0 4mm;
      font-size: 16pt;
      font-weight: 700;
    }

    section {
        background-color: #eee;
        padding: 8px;
    }

    @media screen {
      body {
        padding: 0;
      }

      main {
        max-width: none;
        margin: 0;
      }
    }

    @media print {
      .separator {
        border-color: #222;
      }
    }

  </style>
</head>

<body{{BODY_STYLE_ATTR}}>
  <main>
    {{PRINT_HEADER}}

    <table class="exam" aria-label="Prüfungsfächer"{{EXAM_STYLE_ATTR}}>
      <caption>Prüfungsfächer</caption>
      <colgroup>
        <col class="mark">
        <col class="subject">
      </colgroup>
      <tbody>
        {{EXAM_ROWS}}
      </tbody>
    </table>

    <table class="main" aria-label="Aufgabenfelder und Kursbelegung"{{MAIN_STYLE_ATTR}}>
      <colgroup>
        <col class="field">
        <col class="subject">
        <col class="term">
        <col class="term">
        <col class="term">
        <col class="term">
      </colgroup>
      <thead>
        <tr>
          <th rowspan="2"></th>
          <th rowspan="2">Fächer</th>
          <th colspan="4">Wochenstunden in den Kursen</th>
        </tr>
        <tr>
          <th>J1.1</th>
          <th>J1.2</th>
          <th>J2.1</th>
          <th>J2.2</th>
        </tr>
      </thead>
      <tbody>
        {{MAIN_ROWS}}
      </tbody>
    </table>

    {{OPTIONAL_SECTION}}
  </main>
</body>
</html>
"""


def create_table_html(
    exam_subjects: Sequence[str],
    main_subjects_by_category: Mapping[str, Sequence[str]],
    print_version: bool = False,
    student_name: str = "",
) -> str:
    """Create the full table HTML with dynamic exam and subject rows."""
    exam_rows = _render_exam_rows(exam_subjects)
    main_rows = _render_main_rows(main_subjects_by_category)
    print_header = ""
    body_style_attr = ""
    exam_style_attr = ""
    main_style_attr = ""
    if print_version:
        student_name = student_name.strip()
        if student_name:
            print_header = (
                f'    <h1 class="print-header">Kurswahl von {escape(student_name)}</h1>'
            )
        body_style_attr = ' style="font-size: 13pt;"'
        exam_style_attr = ' style="font-size: 13pt;"'
        main_style_attr = ' style="font-size: 12pt;"'

    optional_section = ""
    if not print_version:
        optional_section = """
       <hr class="separator">
    
        <section aria-labelledby="with-math">
          <h2 class="section-title" id="with-math">
            Möglichkeiten <em>mit</em> Mathe-LF (Prüfungsfächer):
          </h2>
    
          <table class="combinations">
            <thead>
              <tr>
                <th>1.LF</th>
                <th>2.LF</th>
                <th>3.LF</th>
                <th>1.BF</th>
                <th>2.BF</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>M</td>
                <td>Natw/Inf</td>
                <td>D</td>
                <td>Gsw</td>
                <td>bel</td>
              </tr>
              <tr>
                <td></td>
                <td></td>
                <td>FS</td>
                <td>D</td>
                <td>Gsw</td>
              </tr>
              <tr>
                <td></td>
                <td></td>
                <td>Natw/Inf</td>
                <td>D</td>
                <td>Gsw</td>
              </tr>
              <tr>
                <td></td>
                <td></td>
                <td>Gsw</td>
                <td>D</td>
                <td>bel</td>
              </tr>
              <tr>
                <td></td>
                <td></td>
                <td>BK/Mu/Sp</td>
                <td>D</td>
                <td>Gsw</td>
              </tr>
            </tbody>
          </table>
        </section>

    <section aria-labelledby="without-math">
      <h2 class="section-title" id="without-math">
        Möglichkeiten <em>ohne</em> Mathe-LF (Prüfungsfächer):
      </h2>

      <table class="combinations">
        <thead>
          <tr>
            <th>1.LF</th>
            <th>2.LF</th>
            <th>3.LF</th>
            <th>1.BF</th>
            <th>2.BF</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Natw/Inf</td>
            <td>Natw/Inf</td>
            <td>D</td>
            <td>M</td>
            <td>Gsw</td>
          </tr>
        </tbody>
      </table>
    </section>"""

    return (
        HTML_TEMPLATE.replace("{{EXAM_ROWS}}", exam_rows)
        .replace("{{MAIN_ROWS}}", main_rows)
        .replace("{{OPTIONAL_SECTION}}", optional_section)
        .replace("{{PRINT_HEADER}}", print_header)
        .replace("{{BODY_STYLE_ATTR}}", body_style_attr)
        .replace("{{EXAM_STYLE_ATTR}}", exam_style_attr)
        .replace("{{MAIN_STYLE_ATTR}}", main_style_attr)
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


def _normalize_subject_entry(
    entry: str | tuple[str, int | str, int | str, int | str, int | str],
) -> tuple[str, str, str, str, str]:
    if isinstance(entry, str):
        return (entry, "", "", "", "")

    if isinstance(entry, tuple) and len(entry) == 5:
        subject, *values = entry
        normalized_values = ["" if value is None else str(value) for value in values]
        return (str(subject), *normalized_values)

    raise TypeError(
        "Each main subject entry must be a subject name or a 5-tuple "
        "(subject, value1, value2, value3, value4)."
    )


def _render_main_rows(
    main_subjects_by_category: Mapping[
        str, Sequence[str | tuple[str, int | str, int | str, int | str, int | str]]
    ],
) -> str:
    rows: list[str] = []
    for category, subjects in main_subjects_by_category.items():
        if not subjects:
            continue

        normalized_subjects = [_normalize_subject_entry(subject) for subject in subjects]
        first_subject, *first_values = normalized_subjects[0]

        rows.append(
            "      <tr>"
            f'<td rowspan="{len(normalized_subjects)}" class="field-name">{escape(category)}</td>'
            f'<td class="left">{escape(first_subject)}</td>'
            + "".join(f"<td>{escape(value)}</td>" for value in first_values)
            + "</tr>"
        )
        for subject_name, *values in normalized_subjects[1:]:
            rows.append(
                "      <tr>"
                f'<td class="left">{escape(subject_name)}</td>'
                + "".join(f"<td>{escape(value)}</td>" for value in values)
                + "</tr>"
            )

    if not rows:
        rows.append(
            '      <tr><td class="field-name"></td><td class="left"></td><td></td><td></td><td></td><td></td></tr>'
        )

    rows.append(
        '<tr><td colspan="6" style="height: 8px; border: none; padding: 0;"></td></tr>'
    )

    total_values = [0, 0, 0, 0]
    for category, subjects in main_subjects_by_category.items():
        for subject in subjects:
            entry = _normalize_subject_entry(subject)
            for i, value in enumerate(entry[1:]):
                try:
                    total_values[i] += int(value)
                except (TypeError, ValueError):
                    pass

    rows.append(
        '      <tr class="total-row">'
        '<td class="field-name" colspan="2">Wochenstunden</td>'
        + "".join(f"<td><strong>{total}</strong></td>" for total in total_values)
        + "</tr>"
    )
    return "\n".join(rows)
