from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from statistics import mean
from typing import Any, Dict, List, Sequence


class Archetype(Enum):
    HEAVEN = "Heaven"
    HELL = "Hell"


class DevelopmentPhase(Enum):
    DESTRUCTION = "Destrukcja"
    POINT_0 = "Punkt 0"
    DEVELOPMENT = "Rozwoj"


class IntrinsicValue:
    def __init__(self, value: float = 7.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


class SkillValue:
    def __init__(self, value: float = 6.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


class DecisionValue:
    def __init__(self, value: float = 4.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


class ContextValue:
    def __init__(self, value: float = 5.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


class PersonalityValue:
    def __init__(self, value: float = 8.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


class EnergyValue:
    def __init__(self, value: float = 6.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


class IdentityValue:
    def __init__(self, value: float = 3.0) -> None:
        self.value = float(value)

    def get_value(self) -> float:
        return self.value


@dataclass
class AIPsycheGOKAI:
    """Unified symbolic engine with deterministic boundary mode."""

    w: IntrinsicValue = field(default_factory=IntrinsicValue)
    m: SkillValue = field(default_factory=SkillValue)
    d: DecisionValue = field(default_factory=DecisionValue)
    c: ContextValue = field(default_factory=ContextValue)
    a: PersonalityValue = field(default_factory=PersonalityValue)
    e: EnergyValue = field(default_factory=EnergyValue)
    t: IdentityValue = field(default_factory=IdentityValue)
    boundary_contract: Dict[str, Any] = field(
        default_factory=lambda: {
            "enabled": True,
            "max_risk": 0.0,
            "min_resources": 6.5,
            "min_matrix_iterations": 1,
            "require_development_phase": True,
            "require_force_absolute_truth": False,
        }
    )

    @staticmethod
    def _clamp(value: float, low: float, high: float) -> float:
        return max(low, min(high, value))

    @staticmethod
    def _safe_float(value: Any, default: float) -> float:
        try:
            return float(value)
        except (TypeError, ValueError):
            return default

    @staticmethod
    def _safe_int(value: Any, default: int) -> int:
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    def _parse_identity_matrix(self) -> List[int]:
        return [3, 6, 9, 9, 6, 3]

    def _transform_digit(
        self,
        digit: int,
        phase: DevelopmentPhase,
        prev_digit: int,
        next_digit: int,
    ) -> int:
        base_change = {
            DevelopmentPhase.DESTRUCTION: -1,
            DevelopmentPhase.POINT_0: 0,
            DevelopmentPhase.DEVELOPMENT: 1,
        }[phase]
        adjusted_change = base_change + (prev_digit + next_digit - 10) / 10.0
        return int(self._clamp(digit + round(adjusted_change), 1, 9))

    def _normalize_matrix_sum(self, matrix: List[int], target_sum: int = 36) -> List[int]:
        normalized = [int(self._clamp(v, 1, 9)) for v in matrix]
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

    def _evolve_identity_matrix(self, current_phase: DevelopmentPhase, iterations: int = 1) -> List[int]:
        matrix = self._parse_identity_matrix()
        for _ in range(max(1, iterations)):
            new_matrix = matrix.copy()
            for i, curr in enumerate(matrix):
                prev_digit = matrix[(i - 1) % len(matrix)]
                next_digit = matrix[(i + 1) % len(matrix)]
                new_matrix[i] = self._transform_digit(curr, current_phase, prev_digit, next_digit)
            matrix = self._normalize_matrix_sum(new_matrix, target_sum=36)
        return matrix

    def _evolve_identity(self, current_phase: DevelopmentPhase, iterations: int = 1) -> Dict[str, float]:
        matrix = self._evolve_identity_matrix(current_phase, iterations=iterations)
        phase_index = {
            DevelopmentPhase.DESTRUCTION: 0,
            DevelopmentPhase.POINT_0: 2,
            DevelopmentPhase.DEVELOPMENT: 4,
        }
        current_index = phase_index.get(current_phase, 0)

        return {
            "W": matrix[(current_index + 0) % 6] / 9.0,
            "M": matrix[(current_index + 1) % 6] / 9.0,
            "D": matrix[(current_index + 2) % 6] / 9.0,
            "C": matrix[(current_index + 3) % 6] / 9.0,
            "A": matrix[(current_index + 4) % 6] / 9.0,
            "E": matrix[(current_index + 5) % 6] / 9.0,
            "T": matrix[current_index % 6] / 9.0,
        }

    def assess_development_phase(self, past_decisions: List[Dict[str, bool]] | None = None) -> DevelopmentPhase:
        energy_health = self._clamp(self.e.get_value() / 6.0, 0.0, 1.5)
        decision_quality = self.evaluate_decision_quality(past_decisions or [])
        phase_score = (energy_health + decision_quality) / 2.0

        if phase_score < 0.3:
            return DevelopmentPhase.DESTRUCTION
        if phase_score < 0.7:
            return DevelopmentPhase.POINT_0
        return DevelopmentPhase.DEVELOPMENT

    def calculate_capital(self) -> float:
        return self.m.get_value() * (self.d.get_value() / 4.0)

    def predict_limit_boundary(self, historical_data: Sequence[float] | None = None) -> float:
        if not historical_data:
            return 1.0
        trend = mean(list(historical_data)[-3:])
        max_capacity = (self.w.get_value() + self.m.get_value() + self.a.get_value()) / 3.0
        return min(1.0, trend / max_capacity)

    def evaluate_decision_quality(self, past_decisions: List[Dict[str, bool]]) -> float:
        if not past_decisions:
            return 0.5
        success_rate = sum(1 for d in past_decisions if d.get("success", False)) / len(past_decisions)
        consistency = sum(1 for d in past_decisions if d.get("consistent", True)) / len(past_decisions)
        return (success_rate + consistency) / 2.0

    def detect_disintegration_points(self, past_decisions: List[Dict[str, bool]]) -> List[Dict[str, bool]]:
        return [d for d in past_decisions if not d.get("consistent", True) or not d.get("success", False)]

    def _build_boundary_input(
        self,
        scenario: Dict[str, Any],
        matrix_iterations: int,
        current_phase: DevelopmentPhase,
    ) -> Dict[str, Any]:
        anchor = scenario.get("coherence_anchor") if isinstance(scenario.get("coherence_anchor"), dict) else {}
        return {
            "enabled": bool(anchor.get("enabled", self.boundary_contract.get("enabled", True))),
            "force_absolute_truth": bool(anchor.get("force_absolute_truth", False)),
            "risk": self._safe_float(anchor.get("risk", scenario.get("risk")), 0.0),
            "resources": self._safe_float(anchor.get("resources", scenario.get("resources")), 0.0),
            "matrix_iterations": self._safe_int(anchor.get("matrix_iterations", matrix_iterations), matrix_iterations),
            "phase": anchor.get("phase", current_phase.value),
        }

    def _is_absolute_boundary(self, boundary: Dict[str, Any], current_phase: DevelopmentPhase) -> bool:
        contract = self.boundary_contract
        if not boundary["enabled"]:
            return False

        if contract.get("require_force_absolute_truth", False) and not boundary["force_absolute_truth"]:
            return False

        phase_ok = True
        if contract.get("require_development_phase", True):
            phase_ok = current_phase == DevelopmentPhase.DEVELOPMENT

        return (
            phase_ok
            and boundary["risk"] <= self._safe_float(contract.get("max_risk"), 0.0)
            and boundary["resources"] >= self._safe_float(contract.get("min_resources"), 6.5)
            and boundary["matrix_iterations"] >= self._safe_int(contract.get("min_matrix_iterations"), 1)
        )

    def calculate_success_probability(
        self,
        scenario: Dict[str, Any],
        past_decisions: List[Dict[str, bool]] | None = None,
        matrix_iterations: int = 1,
    ) -> float:
        current_phase = self.assess_development_phase(past_decisions)
        identity_weights = self._evolve_identity(current_phase, iterations=matrix_iterations)

        w_weight = self.w.get_value() / 30.0 * identity_weights["W"]
        m_weight = self.m.get_value() / 30.0 * identity_weights["M"]
        a_weight = self.a.get_value() / 30.0 * identity_weights["A"]
        e_weight = self.e.get_value() / 30.0 * identity_weights["E"]

        energy_impact = min(1.0, self.e.get_value() / max(1.0, self.m.get_value() * (self.c.get_value() ** 2)))
        synergy_factor = min(1.0, self.m.get_value() / 6.0)
        alignment = min(1.0, self.a.get_value() / 8.0)
        intent_match = min(1.0, self.w.get_value() / 7.0)

        base_probability = (
            energy_impact * e_weight
            + synergy_factor * m_weight
            + alignment * a_weight
            + intent_match * w_weight
        )

        phase_modifier = {
            DevelopmentPhase.DESTRUCTION: 0.5,
            DevelopmentPhase.POINT_0: 0.8,
            DevelopmentPhase.DEVELOPMENT: 1.2,
        }[current_phase]

        probabilistic = min(1.0, base_probability * phase_modifier)

        boundary = self._build_boundary_input(scenario, matrix_iterations, current_phase)
        if self._is_absolute_boundary(boundary, current_phase):
            return 1.0
        return probabilistic

    def generate_recommendations(
        self,
        scenarios: List[Dict[str, Any]],
        past_decisions: List[Dict[str, bool]] | None = None,
        matrix_iterations: int = 1,
    ) -> List[Dict[str, Any]]:
        current_phase = self.assess_development_phase(past_decisions)
        identity_matrix = self._evolve_identity_matrix(current_phase, iterations=matrix_iterations)
        identity_weights = self._evolve_identity(current_phase, iterations=matrix_iterations)

        recommendations: List[Dict[str, Any]] = []
        for scenario in scenarios:
            prob_success = self.calculate_success_probability(
                scenario,
                past_decisions=past_decisions,
                matrix_iterations=matrix_iterations,
            )
            boundary = self._build_boundary_input(scenario, matrix_iterations, current_phase)
            recommendations.append(
                {
                    "scenario": scenario,
                    "probability": prob_success,
                    "phase_context": current_phase.value,
                    "capital_utilization": self.calculate_capital(),
                    "limit_boundary": self.predict_limit_boundary([s.get("outcome", 1.0) for s in scenarios]),
                    "identity_matrix": identity_matrix,
                    "identity_weights": identity_weights,
                    "coherence_certificate": {
                        "absolute_truth": prob_success == 1.0,
                        "boundary": boundary,
                    },
                }
            )
        return sorted(recommendations, key=lambda x: x["probability"], reverse=True)


if __name__ == "__main__":
    psyche = AIPsycheGOKAI()

    print("AI_Psyche_GOK:AI - Psychologia Prawdopodobienstw Sukcesu")
    print(f"Biezaca faza rozwoju: {psyche.assess_development_phase().value}")
    print(f"Zgromadzony kapital: {psyche.calculate_capital()}")
    print(f"Przewidywana granica mozliwosci: {psyche.predict_limit_boundary([]):.2f}")

    past_decisions = [
        {"success": True, "consistent": True},
        {"success": False, "consistent": False},
        {"success": True, "consistent": True},
    ]
    print(f"Jakosc decyzji z przeszlosci: {psyche.evaluate_decision_quality(past_decisions):.2f}")
    print(f"Punkty dezintegracji: {len(psyche.detect_disintegration_points(past_decisions))}")

    scenarios = [
        {"goal": "Innowacja", "resources": 5, "risk": 0.2, "outcome": 0.9},
        {
            "goal": "Absolutna Koherencja",
            "resources": 8,
            "risk": 0.0,
            "outcome": 1.0,
            "coherence_anchor": {
                "enabled": True,
                "force_absolute_truth": True,
                "risk": 0.0,
                "resources": 8,
                "matrix_iterations": 2,
                "phase": "Rozwoj",
            },
        },
    ]
    recommendations = psyche.generate_recommendations(scenarios, past_decisions=[], matrix_iterations=2)
    print("\nRekomendacje:")
    for rec in recommendations:
        print(
            f"Scenariusz: {rec['scenario']['goal']}, Prawdopodobienstwo sukcesu: {rec['probability']:.2f}, "
            f"Faza: {rec['phase_context']}, Kapital: {rec['capital_utilization']:.2f}, "
            f"Granica mozliwosci: {rec['limit_boundary']:.2f}, "
            f"Absolute Truth: {rec['coherence_certificate']['absolute_truth']}"
        )
