from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List
import sys

ROOT = Path(__file__).resolve().parents[2]
GOKAI_PATH = ROOT / "2_MODULES" / "GOKAI_sys"
if str(GOKAI_PATH) not in sys.path:
    sys.path.append(str(GOKAI_PATH))

from GOKAI_Calculator import AIPsycheGOKAI, DevelopmentPhase  # noqa: E402


@dataclass
class AgentModel:
    psyche: AIPsycheGOKAI = field(default_factory=AIPsycheGOKAI)

    def build_strategy(
        self,
        scenarios: List[Dict[str, float]],
        past_decisions: List[Dict[str, bool]] | None = None,
    ) -> Dict[str, object]:
        recommendations = self.psyche.generate_recommendations(
            scenarios=scenarios,
            past_decisions=past_decisions,
            matrix_iterations=2,
        )
        top = recommendations[0] if recommendations else {
            "probability": 0.0,
            "phase_context": DevelopmentPhase.POINT_0.value,
            "identity_weights": {},
            "scenario": {},
        }

        confidence = float(top.get("probability", 0.0))
        phase = top.get("phase_context", DevelopmentPhase.POINT_0.value)

        focus = "scale"
        if phase == DevelopmentPhase.DESTRUCTION.value:
            focus = "stabilize"
        elif phase == DevelopmentPhase.POINT_0.value:
            focus = "recalibrate"

        if confidence < 0.5 and phase == DevelopmentPhase.DESTRUCTION.value:
            focus = "containment"

        return {
            "focus": focus,
            "confidence": round(confidence, 4),
            "phase": phase,
            "selected_scenario": top.get("scenario", {}),
            "weights": top.get("identity_weights", {}),
            "formula_score": top.get("formula_score", self.psyche.formula_score()),
        }


if __name__ == "__main__":
    agent = AgentModel()
    scenarios = [
        {"goal": "Innowacja", "resources": 7, "risk": 0.2, "outcome": 0.86},
        {"goal": "Stabilizacja", "resources": 5, "risk": 0.1, "outcome": 0.71},
    ]
    decisions = [
        {"success": True, "consistent": True},
        {"success": False, "consistent": True},
        {"success": True, "consistent": True},
    ]
    print(agent.build_strategy(scenarios, decisions))
