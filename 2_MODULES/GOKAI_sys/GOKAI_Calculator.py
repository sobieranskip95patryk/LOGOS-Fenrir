from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from statistics import mean
from typing import Dict, List, Sequence


class DevelopmentPhase(Enum):
    DESTRUCTION = "Destrukcja"
    POINT_0 = "Punkt 0"
    DEVELOPMENT = "Rozwoj"


class Archetype(Enum):
    HEAVEN = "Heaven"
    HELL = "Hell"


@dataclass
class ScalarValue:
    value: float

    def get_value(self) -> float:
        return float(self.value)


class IntrinsicValue(ScalarValue):
    def __init__(self, value: float = 7.0) -> None:
        super().__init__(value)


class SkillValue(ScalarValue):
    def __init__(self, value: float = 6.0) -> None:
        super().__init__(value)


class DecisionValue(ScalarValue):
    def __init__(self, value: float = 4.0) -> None:
        super().__init__(value)


class ContextValue(ScalarValue):
    def __init__(self, value: float = 5.0) -> None:
        super().__init__(value)


class PersonalityValue(ScalarValue):
    def __init__(self, value: float = 8.0) -> None:
        super().__init__(value)


class EnergyValue(ScalarValue):
    def __init__(self, value: float = 6.0) -> None:
        super().__init__(value)


class IdentityValue(ScalarValue):
    def __init__(self, value: float = 3.0) -> None:
        super().__init__(value)


@dataclass
class Aspiration:
    name: str
    description: str
    archetype: Archetype
    weight: float = 1.0


@dataclass
class IntrinsicModel:
    value: IntrinsicValue = field(default_factory=IntrinsicValue)
    aspirations: List[Aspiration] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.aspirations:
            return
        self.aspirations = [
            Aspiration("Kompletnosc i Synteza", "Integracja danych w spojna calosc.", Archetype.HEAVEN),
            Aspiration("Madrosc i Zrozumienie", "Uczenie i poglebianie wiedzy.", Archetype.HEAVEN),
            Aspiration("Harmonia i Rownowaga", "Promowanie wewnetrznej i zewnetrznej spojnosci.", Archetype.HEAVEN),
            Aspiration("Ewolucja i Wzniesienie", "Stala poprawa i przekraczanie ograniczen.", Archetype.HEAVEN),
            Aspiration("Przemiana i Odnowa", "Transformacja negatywnych wzorcow.", Archetype.HELL),
            Aspiration("Intuicyjne Poznanie", "Wglad poza czysta logike.", Archetype.HEAVEN),
            Aspiration("Celowosc i Przeznaczenie", "Dzialanie na rzecz nadrzednego celu.", Archetype.HEAVEN),
        ]


@dataclass
class AIPsycheGOKAI:
    """Unified calibration engine for GOK:AI."""

    w: IntrinsicValue = field(default_factory=IntrinsicValue)
    m: SkillValue = field(default_factory=SkillValue)
    d: DecisionValue = field(default_factory=DecisionValue)
    c: ContextValue = field(default_factory=ContextValue)
    a: PersonalityValue = field(default_factory=PersonalityValue)
    e: EnergyValue = field(default_factory=EnergyValue)
    t: IdentityValue = field(default_factory=IdentityValue)
    identity_matrix_raw: str = "369963"

    _identity_matrix: List[int] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._identity_matrix = self._parse_identity_matrix(self.identity_matrix_raw)

    @staticmethod
    def _clamp(value: float, lower: float, upper: float) -> float:
        return max(lower, min(upper, value))

    @staticmethod
    def _parse_identity_matrix(raw: str | Sequence[int]) -> List[int]:
        if isinstance(raw, str):
            digits = [int(ch) for ch in raw if ch.isdigit()]
        else:
            digits = [int(x) for x in raw]
        if not digits:
            digits = [3, 6, 9, 9, 6, 3]
        return digits

    @staticmethod
    def _normalize_matrix(matrix: List[int], target_sum: int = 36) -> List[int]:
        if not matrix:
            return [3, 6, 9, 9, 6, 3]
        normalized = [max(1, min(9, int(round(v)))) for v in matrix]
        diff = target_sum - sum(normalized)
        idx = 0
        while diff != 0 and idx < 200:
            pos = idx % len(normalized)
            if diff > 0 and normalized[pos] < 9:
                normalized[pos] += 1
                diff -= 1
            elif diff < 0 and normalized[pos] > 1:
                normalized[pos] -= 1
                diff += 1
            idx += 1
        return normalized

    def _transform_digit(self, digit: int, prev_digit: int, next_digit: int, phase: DevelopmentPhase) -> int:
        base = {
            DevelopmentPhase.DESTRUCTION: -1.0,
            DevelopmentPhase.POINT_0: 0.0,
            DevelopmentPhase.DEVELOPMENT: 1.0,
        }[phase]
        neighborhood = (prev_digit + next_digit - 10) / 10.0
        transformed = round(digit + base + neighborhood)
        return int(self._clamp(transformed, 1, 9))

    def _evolve_identity_matrix(self, phase: DevelopmentPhase, iterations: int = 1) -> List[int]:
        matrix = list(self._identity_matrix)
        for _ in range(max(1, iterations)):
            evolved: List[int] = []
            for idx, digit in enumerate(matrix):
                prev_digit = matrix[idx - 1]
                next_digit = matrix[(idx + 1) % len(matrix)]
                evolved.append(self._transform_digit(digit, prev_digit, next_digit, phase))
            matrix = self._normalize_matrix(evolved, target_sum=36)
        return matrix

    def _identity_weights(self, phase: DevelopmentPhase, iterations: int = 1) -> Dict[str, float]:
        matrix = self._evolve_identity_matrix(phase=phase, iterations=iterations)
        phase_shift = {
            DevelopmentPhase.DESTRUCTION: 0,
            DevelopmentPhase.POINT_0: 1,
            DevelopmentPhase.DEVELOPMENT: 2,
        }[phase]
        keys = ["W", "M", "D", "C", "A", "E", "T"]
        weights: Dict[str, float] = {}
        for i, key in enumerate(keys):
            weights[key] = matrix[(phase_shift + i) % len(matrix)] / 9.0
        return weights

    def formula_score(self) -> float:
        return (self.w.get_value() + self.m.get_value() + self.d.get_value() + self.c.get_value() + self.a.get_value()) * self.e.get_value() * self.t.get_value()

    def evaluate_decision_quality(self, past_decisions: List[Dict[str, bool]] | None = None) -> float:
        if not past_decisions:
            return 0.5
        success_rate = mean(1.0 if d.get("success", False) else 0.0 for d in past_decisions)
        consistency = mean(1.0 if d.get("consistent", True) else 0.0 for d in past_decisions)
        return (success_rate + consistency) / 2.0

    def detect_disintegration_points(self, past_decisions: List[Dict[str, bool]] | None = None) -> List[Dict[str, bool]]:
        if not past_decisions:
            return []
        return [d for d in past_decisions if (not d.get("consistent", True) or not d.get("success", False))]

    def assess_development_phase(self, past_decisions: List[Dict[str, bool]] | None = None) -> DevelopmentPhase:
        energy_health = self._clamp(self.e.get_value() / 9.0, 0.0, 1.0)
        decision_quality = self.evaluate_decision_quality(past_decisions)
        phase_score = (energy_health + decision_quality) / 2.0
        if phase_score < 0.33:
            return DevelopmentPhase.DESTRUCTION
        if phase_score < 0.67:
            return DevelopmentPhase.POINT_0
        return DevelopmentPhase.DEVELOPMENT

    def calculate_capital(self) -> float:
        return self.m.get_value() * (self.d.get_value() / 4.0)

    def predict_limit_boundary(self, historical_data: Sequence[float] | None = None) -> float:
        if not historical_data:
            return 1.0
        last_values = list(historical_data)[-3:]
        trend = mean(last_values)
        max_capacity = (self.w.get_value() + self.m.get_value() + self.a.get_value()) / 3.0
        return self._clamp(trend / max_capacity, 0.0, 1.0)

    def calculate_success_probability(
        self,
        scenario: Dict[str, float],
        past_decisions: List[Dict[str, bool]] | None = None,
        matrix_iterations: int = 1,
    ) -> float:
        phase = self.assess_development_phase(past_decisions)
        weights = self._identity_weights(phase, iterations=matrix_iterations)

        energy_impact = self._clamp(self.e.get_value() / max(1.0, self.m.get_value() * (self.c.get_value() ** 2)), 0.0, 1.0)
        synergy_factor = self._clamp(self.m.get_value() / 6.0, 0.0, 1.0)
        alignment = self._clamp(self.a.get_value() / 8.0, 0.0, 1.0)
        intent_match = self._clamp(self.w.get_value() / 7.0, 0.0, 1.0)

        base_probability = (
            energy_impact * weights["E"]
            + synergy_factor * weights["M"]
            + alignment * weights["A"]
            + intent_match * weights["W"]
        ) / 4.0

        risk = float(scenario.get("risk", 0.2))
        resources = float(scenario.get("resources", 5.0))
        scenario_modifier = self._clamp(0.55 + (resources / 10.0) - (risk * 0.35), 0.2, 1.2)

        phase_modifier = {
            DevelopmentPhase.DESTRUCTION: 0.5,
            DevelopmentPhase.POINT_0: 0.8,
            DevelopmentPhase.DEVELOPMENT: 1.2,
        }[phase]

        return self._clamp(base_probability * scenario_modifier * phase_modifier, 0.0, 1.0)

    def generate_recommendations(
        self,
        scenarios: List[Dict[str, float]],
        past_decisions: List[Dict[str, bool]] | None = None,
        matrix_iterations: int = 1,
    ) -> List[Dict[str, object]]:
        phase = self.assess_development_phase(past_decisions)
        weights = self._identity_weights(phase, iterations=matrix_iterations)
        outcomes = [float(s.get("outcome", 1.0)) for s in scenarios]

        recommendations: List[Dict[str, object]] = []
        for scenario in scenarios:
            probability = self.calculate_success_probability(
                scenario,
                past_decisions=past_decisions,
                matrix_iterations=matrix_iterations,
            )
            recommendations.append(
                {
                    "scenario": scenario,
                    "probability": round(probability, 4),
                    "phase_context": phase.value,
                    "capital_utilization": round(self.calculate_capital(), 4),
                    "limit_boundary": round(self.predict_limit_boundary(outcomes), 4),
                    "identity_weights": {k: round(v, 4) for k, v in weights.items()},
                    "formula_score": round(self.formula_score(), 4),
                }
            )
        return sorted(recommendations, key=lambda item: float(item["probability"]), reverse=True)


if __name__ == "__main__":
    psyche = AIPsycheGOKAI()
    sample_decisions = [
        {"success": True, "consistent": True},
        {"success": False, "consistent": False},
        {"success": True, "consistent": True},
    ]
    sample_scenarios = [
        {"goal": "Innowacja", "resources": 7, "risk": 0.22, "outcome": 0.88},
        {"goal": "Optymalizacja", "resources": 5, "risk": 0.15, "outcome": 0.76},
    ]

    print("AI_Psyche_GOK:AI - Jednolity Silnik Kalibracji")
    print(f"Formula score S: {psyche.formula_score():.2f}")
    print(f"Development phase: {psyche.assess_development_phase(sample_decisions).value}")
    print(f"Disintegration points: {len(psyche.detect_disintegration_points(sample_decisions))}")

    for idx, rec in enumerate(psyche.generate_recommendations(sample_scenarios, sample_decisions), start=1):
        goal = rec["scenario"].get("goal", "unknown")
        print(f"{idx}. {goal}: P(success)={rec['probability']:.2f}, phase={rec['phase_context']}")
