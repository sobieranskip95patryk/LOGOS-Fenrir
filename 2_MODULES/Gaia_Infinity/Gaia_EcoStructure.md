# Gaia EcoStructure

`Gaia_Infinity` dostarcza sygnal ekologiczny dla pipeline GOK:AI.

## Parametry

- `temperature`
- `humidity`
- `co2_levels`
- `health_index`

## Integracja

1. `PlanetaryAILoop.update_ecosystem()` aktualizuje dane.
2. `PlanetaryAILoop.sync_energy()` mapuje `health_index` na energie `E` (1..9).
3. `AIPsycheGOKAI` uzywa nowej energii do rekalibracji prawdopodobienstwa sukcesu.
