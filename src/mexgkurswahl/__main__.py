import sys

from PySide6.QtWidgets import QApplication

from mexgkurswahl.controller import MainController
from mexgkurswahl.gui import MainWindow


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    mainController = MainController(window)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
