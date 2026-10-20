from copy import deepcopy

from .bw_oberstufe import RULES as BW_OBERSTUFE_RULES

_RULESETS = {
    "bw_oberstufe": BW_OBERSTUFE_RULES,
}


def load_rules(rule_set="bw_oberstufe"):
    """Lädt ein Regelset für die Kurswahl aus Python-Definitionen."""

    try:
        return deepcopy(_RULESETS[rule_set])
    except KeyError as exc:
        raise ValueError(f"Regelset '{rule_set}' wurde nicht gefunden.") from exc


def list_available_rules():
    """Listet alle verfügbaren Python-Regelsets."""

    return sorted(_RULESETS.keys())


__all__ = ["load_rules", "list_available_rules"]
