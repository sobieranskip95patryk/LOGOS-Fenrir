from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict
import random
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
GOKAI_PATH = ROOT / "2_MODULES" / "GOKAI_sys"
if str(GOKAI_PATH) not in sys.path:
    sys.path.append(str(GOKAI_PATH))

from GOKAI_Calculator import AIPsycheGOKAI  # noqa: E402


@dataclass
class PlanetaryAILoop:
    psyche: AIPsycheGOKAI = field(default_factory=AIPsycheGOKAI)
    eco_data: Dict[str, float] = field(default_factory=lambda: {
        "temperature": 15.0,
        "humidity": 60.0,
        "co2_levels": 400.0,
        "health_index": 0.70,
    })
    update_interval: int = 3600
    seed: int = 369963

    def __post_init__(self) -> None:
        random.seed(self.seed)

    def update_ecosystem(self) -> Dict[str, float]:
        self.eco_data["temperature"] += random.uniform(-0.8, 0.8)
        self.eco_data["humidity"] += random.uniform(-2.0, 2.0)
        self.eco_data["co2_levels"] += random.uniform(-5.0, 5.0)

        # Heuristic ecosystem health score normalized to 0..1
        health = 1.0
        health -= abs(self.eco_data["temperature"] - 15.0) / 30.0
        health -= abs(self.eco_data["humidity"] - 60.0) / 120.0
        health -= abs(self.eco_data["co2_levels"] - 400.0) / 1200.0
        self.eco_data["health_index"] = max(0.0, min(1.0, health))
        return dict(self.eco_data)

    def sync_energy(self) -> float:
        self.psyche.e.value = max(1.0, min(9.0, round(self.eco_data["health_index"] * 9.0, 2)))
        return self.psyche.e.get_value()

    def step(self) -> Dict[str, float]:
        eco = self.update_ecosystem()
        energy = self.sync_energy()
        eco["energy"] = energy
        eco["timestamp"] = time.time()
        return eco


if __name__ == "__main__":
    loop = PlanetaryAILoop()
    print(loop.step())
