# Voice Agent Prototype

## Cel

Prototyp glosowego wejscia do pipeline GOK:AI.

## Przeplyw

1. Uzytkownik wypowiada komende (np. "Status Apex Infiniti").
2. Warstwa Voice mapuje intencje do zapytania o `Apex_Reality_Map.json`.
3. Odpowiedz zawiera faze, energie, prawdopodobienstwo sukcesu i fokus strategii.

## Integracja

- Web Speech API / Google Assistant / Dialogflow (opcjonalnie)
- Endpoint danych: `5_SIMULATION_ENGINE/Apex_Reality_Map.json`
