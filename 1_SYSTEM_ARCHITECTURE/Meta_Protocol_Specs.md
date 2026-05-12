# Meta Protocol Specifications

## Overview

Meta Protocol (MP) definiuje kontrakt miedzy modulami pipeline GOK:AI.

## Data Flow

Wejscie:
- kontekst (`C`)
- historia decyzji (`D`)
- intencja (`W`)
- dane ekologiczne (`Gaia_Infinity`)

Przetwarzanie:
1. Kalibracja przez `AIPsycheGOKAI`
2. Modulacja wag przez matryce `<369963>`
3. Wyznaczenie fazy rozwoju
4. Ranking scenariuszy i plan agenta

Wyjscie:
```json
{
  "probability": 0.74,
  "matrix": [3, 6, 9, 9, 6, 3],
  "weights": {"W": 1.0, "M": 0.67},
  "phase": "Punkt 0"
}
```

## Technical Baseline

- Python 3.10+
- Brak wymaganych zewnetrznych bibliotek (core)
- Format wymiany: JSON
