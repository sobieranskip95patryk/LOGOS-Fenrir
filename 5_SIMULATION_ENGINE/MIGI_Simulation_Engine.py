from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List
import json
import random
import sys

ROOT = Path(__file__).resolve().parents[1]
GOKAI_PATH = ROOT / "2_MODULES" / "GOKAI_sys"
META_PATH = ROOT / "2_MODULES" / "MetaGenius_AGI"
GAIA_PATH = ROOT / "2_MODULES" / "Gaia_Infinity"

for p in (GOKAI_PATH, META_PATH, GAIA_PATH):
    if str(p) not in sys.path:
        sys.path.append(str(p))

from GOKAI_Calculator import AIPsycheGOKAI  # noqa: E402
from Agent_Model import AgentModel  # noqa: E402
from Planetary_AI_Loop import PlanetaryAILoop  # noqa: E402


@dataclass
class MIGISimulationEngine:
    psyche: AIPsycheGOKAI = field(default_factory=AIPsycheGOKAI)
    seed: int = 369963

    def __post_init__(self) -> None:
        random.seed(self.seed)
        self.agent = AgentModel(self.psyche)
        self.gaia = PlanetaryAILoop(self.psyche)
        self.pipeline_stages = [
            "Input",
            "Przejscie do GOK:AI",
            "AI_Psyche_GOK:AI",
            "Silnik Baza",
            "Mix Tape Aktywator",
            "Wynik",
        ]

    def _build_scenarios(self) -> List[Dict[str, float]]:
        return [
            {
                "goal": "Innowacja",
                "resources": round(random.uniform(4, 8), 2),
                "risk": round(random.uniform(0.1, 0.35), 2),
                "outcome": round(random.uniform(0.6, 0.95), 2),
            },
            {
                "goal": "Optymalizacja",
                "resources": round(random.uniform(3, 7), 2),
                "risk": round(random.uniform(0.05, 0.3), 2),
                "outcome": round(random.uniform(0.55, 0.9), 2),
            },
        ]

    def simulate(self, cycles: int = 3) -> List[Dict[str, object]]:
        results: List[Dict[str, object]] = []
        past_decisions: List[Dict[str, bool]] = [
            {"success": True, "consistent": True},
            {"success": False, "consistent": True},
            {"success": True, "consistent": True},
        ]

        for step in range(1, cycles + 1):
            eco = self.gaia.step()
            scenarios = self._build_scenarios()

            recommendations = self.psyche.generate_recommendations(
                scenarios=scenarios,
                past_decisions=past_decisions,
                matrix_iterations=2,
            )
            strategy = self.agent.build_strategy(scenarios, past_decisions)
            top = recommendations[0]

            current = {
                "step": step,
                "stage": self.pipeline_stages[step % len(self.pipeline_stages)],
                "phase": top["phase_context"],
                "matrix": self.psyche._identity_matrix,
                "energy": eco["energy"],
                "probability": top["probability"],
                "strategy": strategy,
            }
            results.append(current)

            past_decisions.append(
                {
                    "success": float(top["probability"]) >= 0.62,
                    "consistent": strategy["focus"] != "containment",
                }
            )

        return results

    def export_reality_map(self, output_path: Path, cycles: int = 3) -> Dict[str, object]:
        simulation = self.simulate(cycles=cycles)
        payload = {
            "metadata": {
                "version": "1.0",
                "engine": "MIGI_Simulation_Engine",
                "cycles": cycles,
            },
            "pipeline": simulation,
        }
        output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        return payload


if __name__ == "__main__":
    engine = MIGISimulationEngine()
    output_file = Path(__file__).resolve().parent / "Apex_Reality_Map.json"
    data = engine.export_reality_map(output_file, cycles=6)
    for row in data["pipeline"]:
        print(
            f"Step {row['step']}: phase={row['phase']} | P={row['probability']:.2f} | energy={row['energy']:.2f}"
        )
