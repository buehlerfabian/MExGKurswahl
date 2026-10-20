# MExG Kurswahl

Die Regeln für die Kursvalidierung liegen unter
[src/mexgkurswahl/rules/](./src/mexgkurswahl/rules/) als Python-Module.

## Bedingte Regeln (`conditional_rules`)

Neben Grundregeln (z. B. Mindestanzahl LK) können komplexe Wenn-Dann-Regeln
hinterlegt werden:

- `when`: Bedingung, die eine Regel aktiviert
- `forbid`: Kombinationen, die dann verboten sind
- `require_all`: Kombinationen, die dann alle vorhanden sein müssen
- `require_any`: Kombinationen, von denen mindestens eine vorhanden sein muss
- `message`: optionale benutzerdefinierte Fehlermeldung

Beispiel:

```python
{
    "id": "mathematik-lk-kein-physik-lk",
    "when": {"subject": "Mathematik", "level": "LK"},
    "forbid": [{"subject": "Physik", "level": "LK"}],
    "message": "Wenn Mathematik als LK gewählt wurde, darf Physik nicht ebenfalls als LK gewählt werden.",
}
```