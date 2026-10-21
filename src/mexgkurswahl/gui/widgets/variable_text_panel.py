from __future__ import annotations

from collections.abc import Iterable

from PySide6.QtWidgets import QLabel, QTextEdit, QVBoxLayout, QWidget


class VariableTextPanel(QWidget):
    """Left-side text panel for dynamic, variable information."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

        layout = QVBoxLayout(self)
        title = QLabel("Information", self)
        title.setStyleSheet("font-size: 18px; font-weight: 600;")

        self._text_box = QTextEdit(self)
        self._text_box.setReadOnly(True)
        self._text_box.setPlaceholderText("Textual information will appear here.")

        layout.addWidget(title)
        layout.addWidget(self._text_box)

    def set_info_text(self, text: str) -> None:
        """Replace panel text with a single string."""
        self._text_box.setPlainText(text)

    def set_info_lines(self, lines: Iterable[str]) -> None:
        """Replace panel text with multiple lines."""
        self._text_box.setPlainText("\n".join(lines))

    def append_info_line(self, line: str) -> None:
        """Append one line to the panel text."""
        current = self._text_box.toPlainText()
        new_text = f"{current}\n{line}" if current else line
        self._text_box.setPlainText(new_text)
