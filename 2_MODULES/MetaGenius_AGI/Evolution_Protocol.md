# Evolution Protocol for MetaGenius_AGI

## Cel

Protokol opisuje jak agent adaptuje strategie na podstawie:
- fazy rozwoju (`Destrukcja`, `Punkt 0`, `Rozwoj`),
- oceny decyzji historycznych,
- wag tozsamosci wyznaczonych z matrycy `<369963>`.

## Reguly

1. `Destrukcja` -> priorytet stabilizacji i ograniczania ryzyka.
2. `Punkt 0` -> priorytet rekalibracji.
3. `Rozwoj` -> priorytet skalowania i ekspansji.

## Wejscie

- Rekomendacje z `AIPsycheGOKAI.generate_recommendations`
- Historia decyzji

## Wyjscie

- Plan strategiczny agenta (`focus`, `confidence`, `phase`, `selected_scenario`).
