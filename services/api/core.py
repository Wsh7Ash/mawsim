"""Domain logic for the Mawsim runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "mawsim",
  "title": "Mawsim",
  "tagline": "Simulation-first crowd flow, evacuation, and heat-stress planning platform.",
  "description": "Simulation-first crowd flow, evacuation, and heat-risk planning digital twin.",
  "commit": "feat: initialize Mawsim crowd simulation MVP",
  "ui": "studio",
  "banner": "FICTIONAL VENUE SIMULATION - NOT OPERATIONAL SAFETY CERTIFICATION",
  "domain": "fictional crowd-flow and heat-risk simulation",
  "endpoints": [
    "POST /v1/venues",
    "POST /v1/scenarios",
    "POST /v1/simulation-runs",
    "POST /v1/simulation-runs/{id}/cancel",
    "GET /v1/simulation-runs/{id}/metrics",
    "POST /v1/reports/export",
    "POST /v1/scenarios/compare"
  ],
  "tables": [
    "venues",
    "zones",
    "portals",
    "barriers",
    "populations",
    "scenarios",
    "simulation_runs",
    "metrics",
    "heat_profiles",
    "incident_events"
  ],
  "roadmap": [
    "ORCA comparison study",
    "WebXR training mode",
    "transit arrival module",
    "validated WBGT adapter",
    "GPU benchmark",
    "external peer review protocol"
  ]
}
''')
SEED = json.loads(r'''
{
  "venue": "Festival Square Demo Venue",
  "scenarios": [
    {
      "id": "normal-egress",
      "agents": 2500,
      "exits": 4,
      "blocked_exits": 0,
      "temperature_c": 32,
      "humidity": 45
    },
    {
      "id": "blocked-gate",
      "agents": 2500,
      "exits": 4,
      "blocked_exits": 1,
      "temperature_c": 32,
      "humidity": 45
    },
    {
      "id": "heat-wave",
      "agents": 2500,
      "exits": 4,
      "blocked_exits": 0,
      "temperature_c": 42,
      "humidity": 55
    }
  ],
  "zones": [
    {
      "id": "z1",
      "name": "Main Plaza",
      "capacity": 3000
    }
  ]
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


import random


def validate_scenario(scenario):
    if scenario["agents"] <= 0:
        raise ValueError("agents must be positive")
    if scenario["exits"] <= scenario["blocked_exits"]:
        raise ValueError("at least one usable exit is required")
    return True


def heat_risk(temperature_c, humidity):
    score = temperature_c + humidity * 0.08
    if score >= 46:
        return "high"
    if score >= 38:
        return "elevated"
    return "normal"


def run_simulation(seed, scenario):
    validate_scenario(scenario)
    rng = random.Random(seed)
    usable_exits = scenario["exits"] - scenario["blocked_exits"]
    base_time = scenario["agents"] / (usable_exits * 42)
    jitter = rng.random()
    evacuation_minutes = round(base_time + jitter, 2)
    density_peak = round(scenario["agents"] / (usable_exits * 650), 2)
    return {"evacuation_minutes": evacuation_minutes, "density_peak": density_peak, "heat_risk": heat_risk(scenario["temperature_c"], scenario["humidity"])}


def compare_runs(a, b):
    return {"evacuation_delta_minutes": round(b["evacuation_minutes"] - a["evacuation_minutes"], 2), "density_delta": round(b["density_peak"] - a["density_peak"], 2)}


def run_demo(payload=None):
    normal = run_simulation(7, SEED["scenarios"][0])
    blocked = run_simulation(7, SEED["scenarios"][1])
    return {"normal": normal, "blocked_gate": blocked, "comparison": compare_runs(normal, blocked)}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
