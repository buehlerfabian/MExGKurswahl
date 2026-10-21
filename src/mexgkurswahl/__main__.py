from __future__ import annotations

from importlib import import_module


def main() -> int:
    """Application entry point used by `python -m mexgkurswahl`."""
    try:
        gui_app = import_module("gui.mexgkurswahl_gui.app")
    except ImportError:
        gui_app = import_module("mexgkurswahl_gui.app")

    return gui_app.run()


if __name__ == "__main__":
    raise SystemExit(main())
