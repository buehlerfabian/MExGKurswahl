import json
from importlib.resources import files


def load_rules(rule_set="bw_oberstufe"):
    """Lädt ein Regelset für die Kurswahl aus einer JSON-Datei."""

    resource = files(__package__ or "mexgkurswahl.rules").joinpath(f"{rule_set}.json")
    try:
        data = resource.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ValueError(f"Regelset '{rule_set}' wurde nicht gefunden.") from exc

    return json.loads(data)


def list_available_rules():
    """Listet alle verfügbaren JSON-Regelsets."""

    return sorted(
        file.name.removesuffix(".json")
        for file in files(__package__ or "mexgkurswahl.rules").iterdir()
        if file.name.endswith(".json")
    )


__all__ = ["load_rules", "list_available_rules"]
