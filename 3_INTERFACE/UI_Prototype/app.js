const raw = document.getElementById("raw");
const phaseEl = document.getElementById("phase");
const probEl = document.getElementById("probability");
const energyEl = document.getElementById("energy");
const focusEl = document.getElementById("focus");
const matrixEl = document.getElementById("matrix");

const fallback = {
  metadata: { source: "fallback" },
  pipeline: [
    {
      step: 1,
      phase: "Punkt 0",
      probability: 0.78,
      energy: 6.1,
      matrix: [3, 6, 9, 9, 6, 3],
      strategy: { focus: "recalibrate" }
    }
  ]
};

function render(data) {
  const row = (data.pipeline && data.pipeline.length) ? data.pipeline[data.pipeline.length - 1] : fallback.pipeline[0];
  phaseEl.textContent = row.phase;
  probEl.textContent = (Number(row.probability) * 100).toFixed(1) + "%";
  energyEl.textContent = Number(row.energy).toFixed(2);
  focusEl.textContent = row.strategy?.focus || "-";
  matrixEl.textContent = "<" + (row.matrix || [3, 6, 9, 9, 6, 3]).join("") + ">";
  raw.textContent = JSON.stringify(data, null, 2);
}

async function loadStatus() {
  try {
    const res = await fetch("../../5_SIMULATION_ENGINE/Apex_Reality_Map.json?ts=" + Date.now());
    if (!res.ok) throw new Error("HTTP " + res.status);
    const data = await res.json();
    render(data);
  } catch (_err) {
    render(fallback);
  }
}

document.getElementById("refresh").addEventListener("click", loadStatus);
loadStatus();
