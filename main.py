"""Q187x51 — Darion Kellar's quantum fleet, fifty-one waves, one engine.

Q187x51 extends Q187x50: it keeps the Quantum187 registry of 187 divisions
EXACTLY (87 merged live quantum repos on kimanicollier44-cmyk — 57 quantum-
named + 23 quantum physics labs + 7 quantum-adjacent — plus its 100 planned
divisions), then adds the Q187x2 wave (divisions 188-374), the Q187x3 wave
(divisions 375-561), the Q187x4 wave (divisions 562-748), the Q187x5 wave
(divisions 749-935), the Q187x6 wave (divisions 936-1122), the Q187x7 wave
(divisions 1123-1309), the Q187x8 wave (divisions 1310-1496), the Q187x9
wave (divisions 1497-1683), the Q187x10 wave (divisions 1684-1870), the
Q187x11 wave (divisions 1871-2057), the Q187x12 wave (divisions 2058-2244),
the Q187x13 wave (divisions 2245-2431), the Q187x14 wave (divisions
2432-2618), the Q187x15 wave (divisions 2619-2805), the Q187x16 wave
(divisions 2806-2992), the Q187x17 wave (divisions 2993-3179), the Q187x18
wave (divisions 3180-3366), the Q187x19 wave (divisions 3367-3553), the
Q187x20 wave (divisions 3554-3740), the Q187x21 wave (divisions 3741-3927),
the Q187x22 wave (divisions 3928-4114), the Q187x23 wave (divisions
4115-4301), the Q187x24 wave (divisions 4302-4488), the Q187x25 wave
(divisions 4489-4675), the Q187x26 wave (divisions 4676-4862), the Q187x27
wave (divisions 4863-5049), the Q187x28 wave (divisions 5050-5236), the
Q187x29 wave (divisions 5237-5423), the Q187x30 wave (divisions 5424-5610),
the Q187x31 wave (divisions 5611-5797), the Q187x32 wave (divisions
5798-5984), the Q187x33 wave (divisions 5985-6171), the Q187x34 wave
(divisions 6172-6358), the Q187x35 wave (divisions 6359-6545), the Q187x36
wave (divisions 6546-6732), the Q187x37 wave (divisions 6733-6919), the
Q187x38 wave (divisions 6920-7106), the Q187x39 wave (divisions 7107-7293),
the Q187x40 wave (divisions 7294-7480), the Q187x41 wave (divisions
7481-7667), the Q187x42 wave (divisions 7668-7854), the Q187x43 wave
(divisions 7855-8041), the Q187x44 wave (divisions 8042-8228), the Q187x45
wave (divisions 8229-8415), the Q187x46 wave (divisions 8416-8602), the
Q187x47 wave (divisions 8603-8789), the Q187x48 wave (divisions 8790-8976),
the Q187x49 wave (divisions 8977-9163), the Q187x50 wave (divisions
9164-9350) and the Q187x51 wave (divisions 9351-9537), every added division
a planned repo to create. 9537 divisions total: 87 merged + 9450 planned,
organised into 14 thematic lanes.
"""

import argparse
import hashlib
import json
import os
import statistics
import sys
import time

PROJECT = "Q187x51"
OWNER = "Darion Kellar"
SOURCE_ACCOUNT = "kimanicollier44-cmyk"

LANES = ('algorithms', 'error-correction', 'quantum-information', 'hardware', 'photonics-networks', 'sensing', 'materials-many-body', 'quantum-ai', 'crypto-security', 'simulation-core', 'physics-frontier', 'adjacent-systems', 'chemistry-simulation', 'control-software')

LANE_TITLES = {
    "algorithms": "Quantum Algorithms",
    "error-correction": "Error Correction & Fault Tolerance",
    "quantum-information": "Quantum Information",
    "hardware": "Qubit Hardware & Control",
    "photonics-networks": "Photonics & Quantum Networks",
    "sensing": "Quantum Sensing & Imaging",
    "materials-many-body": "Materials & Many-Body Physics",
    "quantum-ai": "Quantum AI & Learning",
    "crypto-security": "Quantum Crypto & Security",
    "simulation-core": "Simulation & Core Engines",
    "physics-frontier": "Physics Frontier",
    "adjacent-systems": "Quantum-Adjacent Systems",
    "chemistry-simulation": "Chemistry & Simulation",
    "control-software": "Control, Software & Compilers",
}

DIVISION_KEYS = (
    "id", "lane", "name", "codename", "status", "source_group",
    "purpose", "model_type", "inputs", "outputs", "key_metric",
)


def _topic(name):
    """Human topic from a repo name: strip the -Lab style suffixes."""
    text = name
    for suffix in ("-Lab", "-X", "-Q", "-Sim", "-Router", "-Factory"):
        if text.endswith(suffix):
            text = text[: -len(suffix)]
            break
    return text.replace("-", " ")


def _div(div_id, lane, name, status, source_group, baseline):
    """Build one division dict — identical key shape for all 9537."""
    topic = _topic(name)
    return {
        "id": div_id,
        "lane": lane,
        "name": name,
        "codename": f"Q187-{div_id:03d}",
        "status": status,
        "source_group": source_group,
        "purpose": f"{topic} — {'merged live repo' if status == 'merged' else 'planned repo to create'} division",
        "model_type": "quantum simulation model",
        "inputs": ("division seed", "lane parameter"),
        "outputs": ("division score", "verdict label"),
        "key_metric": "division score",
        "focus": topic.lower(),
        "baseline": baseline,
        "keywords": (name.lower(), topic.lower()),
    }


# --------------------------------------------------------------------------
# THE 9537 DIVISIONS — Quantum187's 187 (87 merged A 57 + B 23 + C 7, then 100
# planned), then the Q187x2 wave (188-374), the Q187x3 wave (375-561), the
# Q187x4 wave (562-748), the Q187x5 wave (749-935), the Q187x6 wave
# (936-1122), the Q187x7 wave (1123-1309), the Q187x8 wave (1310-1496), the
# Q187x9 wave (1497-1683), the Q187x10 wave (1684-1870), the Q187x11 wave
# (1871-2057), the Q187x12 wave (2058-2244), the Q187x13 wave (2245-2431), the
# Q187x14 wave (2432-2618), the Q187x15 wave (2619-2805), the Q187x16 wave
# (2806-2992), the Q187x17 wave (2993-3179), the Q187x18 wave (3180-3366), the
# Q187x19 wave (3367-3553), the Q187x20 wave (3554-3740), the Q187x21 wave
# (3741-3927), the Q187x22 wave (3928-4114), the Q187x23 wave (4115-4301), the
# Q187x24 wave (4302-4488), the Q187x25 wave (4489-4675), the Q187x26 wave
# (4676-4862), the Q187x27 wave (4863-5049), the Q187x28 wave (5050-5236), the
# Q187x29 wave (5237-5423), the Q187x30 wave (5424-5610), the Q187x31 wave
# (5611-5797), the Q187x32 wave (5798-5984), the Q187x33 wave (5985-6171), the
# Q187x34 wave (6172-6358), the Q187x35 wave (6359-6545), the Q187x36 wave
# (6546-6732), the Q187x37 wave (6733-6919), the Q187x38 wave (6920-7106), the
# Q187x39 wave (7107-7293), the Q187x40 wave (7294-7480), the Q187x41 wave
# (7481-7667), the Q187x42 wave (7668-7854), the Q187x43 wave (7855-8041), the
# Q187x44 wave (8042-8228), the Q187x45 wave (8229-8415), the Q187x46 wave
# (8416-8602), the Q187x47 wave (8603-8789), the Q187x48 wave (8790-8976), the
# Q187x49 wave (8977-9163), the Q187x50 wave (9164-9350) and the Q187x51 wave
# (9351-9537), all planned
# --------------------------------------------------------------------------

from divisions_data import DIVISIONS_A, QUANTUM187_NAMES, QUANTUM187_LANES, QUANTUM187_STATUSES, Q187X3_NAMES, Q187X3_LANES, Q187X3_STATUSES, Q187X4_NAMES, Q187X4_LANES, Q187X4_STATUSES, Q187X5_NAMES, Q187X5_LANES, Q187X5_STATUSES, Q187X6_NAMES, Q187X6_LANES, Q187X6_STATUSES, Q187X7_NAMES, Q187X7_LANES, Q187X7_STATUSES, Q187X8_NAMES, Q187X8_LANES, Q187X8_STATUSES, Q187X9_NAMES, Q187X9_LANES, Q187X9_STATUSES, Q187X10_NAMES, Q187X10_LANES, Q187X10_STATUSES, Q187X11_NAMES, Q187X11_LANES, Q187X11_STATUSES, Q187X12_NAMES, Q187X12_LANES, Q187X12_STATUSES, Q187X13_NAMES, Q187X13_LANES, Q187X13_STATUSES, Q187X14_NAMES, Q187X14_LANES, Q187X14_STATUSES, Q187X15_NAMES, Q187X15_LANES, Q187X15_STATUSES, Q187X16_NAMES, Q187X16_LANES, Q187X16_STATUSES, Q187X17_NAMES, Q187X17_LANES, Q187X17_STATUSES, Q187X18_NAMES, Q187X18_LANES, Q187X18_STATUSES, Q187X19_NAMES, Q187X19_LANES, Q187X19_STATUSES, Q187X20_NAMES, Q187X20_LANES, Q187X20_STATUSES, Q187X21_NAMES, Q187X21_LANES, Q187X21_STATUSES, Q187X22_NAMES, Q187X22_LANES, Q187X22_STATUSES, Q187X23_NAMES, Q187X23_LANES, Q187X23_STATUSES, Q187X24_NAMES, Q187X24_LANES, Q187X24_STATUSES, Q187X25_NAMES, Q187X25_LANES, Q187X25_STATUSES, Q187X26_NAMES, Q187X26_LANES, Q187X26_STATUSES, Q187X27_NAMES
from divisions_data2 import DIVISIONS_B, Q187X27_LANES, Q187X27_STATUSES, Q187X28_NAMES, Q187X28_LANES, Q187X28_STATUSES, Q187X29_NAMES, Q187X29_LANES, Q187X29_STATUSES, Q187X30_NAMES, Q187X30_LANES, Q187X30_STATUSES, Q187X31_NAMES, Q187X31_LANES, Q187X31_STATUSES, Q187X32_NAMES, Q187X32_LANES, Q187X32_STATUSES, Q187X33_NAMES, Q187X33_LANES, Q187X33_STATUSES, Q187X34_NAMES, Q187X34_LANES, Q187X34_STATUSES, Q187X35_NAMES, Q187X35_LANES, Q187X35_STATUSES, Q187X36_NAMES, Q187X36_LANES, Q187X36_STATUSES, Q187X37_NAMES, Q187X37_LANES
from divisions_data3 import DIVISIONS_C, Q187X37_STATUSES, Q187X38_NAMES, Q187X38_LANES, Q187X38_STATUSES, Q187X39_NAMES, Q187X39_LANES, Q187X39_STATUSES, Q187X40_NAMES, Q187X40_LANES, Q187X40_STATUSES, Q187X41_NAMES, Q187X41_LANES, Q187X41_STATUSES, Q187X42_NAMES, Q187X42_LANES, Q187X42_STATUSES, Q187X43_NAMES, Q187X43_LANES, Q187X43_STATUSES, Q187X44_NAMES, Q187X44_LANES, Q187X44_STATUSES, Q187X45_NAMES
from divisions_data4 import DIVISIONS_D, Q187X45_LANES, Q187X45_STATUSES, Q187X46_NAMES, Q187X46_LANES, Q187X46_STATUSES, Q187X47_NAMES, Q187X47_LANES, Q187X47_STATUSES, Q187X48_NAMES, Q187X48_LANES, Q187X48_STATUSES, Q187X49_NAMES, Q187X49_LANES, Q187X49_STATUSES, Q187X50_NAMES, Q187X50_LANES, Q187X50_STATUSES

DIVISIONS = DIVISIONS_A + DIVISIONS_B + DIVISIONS_C + DIVISIONS_D

MERGED = tuple(d for d in DIVISIONS if d["status"] == "merged")
PLANNED = tuple(d for d in DIVISIONS if d["status"] == "planned")
MERGED_NAMES = tuple(d["name"] for d in MERGED)
PLANNED_NAMES = tuple(d["name"] for d in PLANNED)

# O(1) indexes — built once, lookups are plain dict hits (no I/O, no scans).
BY_ID = {d["id"]: d for d in DIVISIONS}
BY_NAME = {d["name"].lower(): d for d in DIVISIONS}
BY_CODENAME = {d["codename"].lower(): d for d in DIVISIONS}
BY_LANE = {lane: tuple(d for d in DIVISIONS if d["lane"] == lane)
           for lane in LANES}

_KEYWORD_INDEX = {}
for _d in DIVISIONS:
    for _kw in _d["keywords"]:
        _KEYWORD_INDEX.setdefault(_kw, _d["id"])
    _KEYWORD_INDEX.setdefault(_d["lane"], _d["id"])


def get_division(div_id):
    """O(1) lookup by numeric id."""
    return BY_ID[div_id]


def find_division(query):
    """O(1) lookup by id, name or codename (case-insensitive)."""
    text = str(query).strip().lower()
    if text.isdigit():
        return BY_ID.get(int(text))
    return BY_NAME.get(text) or BY_CODENAME.get(text)


def divisions_in_lane(lane):
    """O(1) lane lookup."""
    return BY_LANE[lane]


def route(query):
    """Route a free-text query to a division via the O(1) keyword index."""
    text = str(query).strip().lower()
    direct = find_division(text)
    if direct:
        return direct
    if text in _KEYWORD_INDEX:
        return BY_ID[_KEYWORD_INDEX[text]]
    for keyword, div_id in _KEYWORD_INDEX.items():
        if keyword in text:
            return BY_ID[div_id]
    return None


# --------------------------------------------------------------------------
# Generic even engine — one model function serves all 9537 divisions
# --------------------------------------------------------------------------

def _seed_int(text):
    return int(hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:8], 16)


def division_model(div_id, seed="q187x51"):
    """Deterministic per-division model: same shape and cost for all 9537."""
    div = BY_ID[div_id]
    raw = _seed_int(f"{div['codename']}:{seed}") % 21  # 0..20 swing
    score = max(0, min(100, div["baseline"] + raw - 10))
    return {
        "id": div["id"],
        "name": div["name"],
        "lane": div["lane"],
        "status": div["status"],
        "focus": div["focus"],
        "metric": div["key_metric"],
        "score": score,
        "verdict": "STRONG" if score >= 80 else ("STEADY" if score >= 65 else "DEVELOPING"),
    }


def lane_model(lane, seed="q187x51"):
    results = [division_model(d["id"], seed) for d in BY_LANE[lane]]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    return {"lane": lane, "title": LANE_TITLES[lane], "mean_score": mean,
            "divisions": results}


# --------------------------------------------------------------------------
# Zero-latency core — local in-memory lookups, measured in microseconds
# --------------------------------------------------------------------------

def latency_self_test(lookups=2000):
    """Measure local O(1) lookup time. Zero NETWORK latency by design;
    local lookups are measured, never claimed to be literally 0.00 ms."""
    samples = []
    for i in range(lookups):
        start = time.perf_counter_ns()
        _ = BY_ID[(i % 9537) + 1]
        _ = BY_NAME["qkd-lab"] if i % 2 else BY_LANE["algorithms"]
        samples.append((time.perf_counter_ns() - start) / 1000.0)  # microseconds
    samples.sort()
    p95 = samples[int(0.95 * len(samples)) - 1]
    return {"lookups": lookups, "mean_us": round(statistics.mean(samples), 3),
            "p95_us": round(p95, 3),
            "note": "zero network latency — local in-memory core, measured microsecond lookups"}


# --------------------------------------------------------------------------
# Deterministic cycle — one pass through all 9537 divisions + sha256 receipt
# --------------------------------------------------------------------------

def q187_cycle(seed="q187x51"):
    results = [division_model(d["id"], seed) for d in DIVISIONS]
    payload = json.dumps(results, sort_keys=True).encode("utf-8")
    receipt = hashlib.sha256(payload).hexdigest()
    return {"seed": seed, "divisions_run": len(results),
            "merged_run": sum(1 for r in results if r["status"] == "merged"),
            "planned_run": sum(1 for r in results if r["status"] == "planned"),
            "order": [r["id"] for r in results],
            "mean_score": round(statistics.mean(r["score"] for r in results), 2),
            "lanes": {lane: lane_model(lane, seed)["mean_score"] for lane in LANES},
            "sha256": receipt, "results": results}


# --------------------------------------------------------------------------
# Renders
# --------------------------------------------------------------------------

def _division_lines(divs):
    return [f"  {d['id']:03d} {d['name']:<52} [{d['status']}] {d['purpose']}"
            for d in divs]


def render_divisions():
    lines = ["Q187X51 — 9537 divisions: 87 merged + 9450 planned, one engine", ""]
    for lane in LANES:
        lines.append(f"[{LANE_TITLES[lane]}]")
        lines.extend(_division_lines(BY_LANE[lane]))
        lines.append("")
    lines.append("Zero network latency — local in-memory core, measured microsecond lookups.")
    return "\n".join(lines)


def render_merged():
    lines = [f"MERGED — {len(MERGED)} live repos from {SOURCE_ACCOUNT}"]
    lines.extend(_division_lines(MERGED))
    return "\n".join(lines)


def render_planned():
    lines = [f"PLANNED — {len(PLANNED)} new quantum repos to create (registry only, not yet built)"]
    lines.extend(_division_lines(PLANNED))
    return "\n".join(lines)


def render_lane(lane):
    model = lane_model(lane)
    lines = [f"{model['title']} — mean score {model['mean_score']}"]
    for r in model["divisions"]:
        lines.append(f"  {r['id']:03d} {r['name']:<52} {r['metric']}: {r['score']} ({r['verdict']})")
    return "\n".join(lines)


def render_division(query):
    div = find_division(query)
    if div is None:
        return f"No division matches {query!r}."
    model = division_model(div["id"])
    lines = [f"{div['id']:03d} {div['name']} ({div['codename']}) — {LANE_TITLES[div['lane']]}",
             f"Status: {div['status']} | Source group: {div['source_group']}",
             f"Purpose: {div['purpose']}",
             f"Model: {div['model_type']} | Focus: {div['focus']}",
             f"Inputs: {', '.join(div['inputs'])} -> Outputs: {', '.join(div['outputs'])}",
             f"Key metric: {div['key_metric']} = {model['score']} ({model['verdict']})"]
    return "\n".join(lines)


def render_cycle():
    cycle = q187_cycle()
    return (f"Q187x51 cycle: {cycle['divisions_run']} divisions in id order "
            f"({cycle['merged_run']} merged + {cycle['planned_run']} planned), "
            f"mean score {cycle['mean_score']}, receipt sha256 {cycle['sha256']}")


def render_latency():
    lat = latency_self_test()
    return (f"Latency self-test: {lat['lookups']} lookups, mean {lat['mean_us']} us, "
            f"p95 {lat['p95_us']} us — zero network latency, local lookups measured "
            f"in microseconds (never claimed as literal 0 ms).")


# --------------------------------------------------------------------------
# SIX CORE LAYER — sits ABOVE the 9537 divisions (not a 9538th division)
# SIx Neural Core pattern: 5-state machine + legal-transition map, hash-
# chained audit ledger, 14 HOLD gates (count grounded in SIx; gate NAMES
# modelled generically, labelled as modelled).
# --------------------------------------------------------------------------

SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}

SIX_PARAMS = {
    "IDLE": {"appearance": "Slowly floating and breathing", "pulse_rate": 0.25,
             "role": "Standby; awaiting a query or cycle."},
    "LISTENING": {"appearance": "Cyan glowing rings", "pulse_rate": 0.6,
                  "role": "Intake: query ingestion for route()."},
    "THINKING": {"appearance": "Rapid neural pulses", "pulse_rate": 3.2,
                 "role": "Processing: routing decision / full 9537-division cycle."},
    "RESPONDING": {"appearance": "Expanding communication waves", "pulse_rate": 1.0,
                   "role": "Output: answer / cycle receipt emission."},
    "LEARNING": {"appearance": "New particles connecting", "pulse_rate": 0.8,
                 "role": "Connecting: append the cycle receipt to the audit ledger."},
}


class IllegalTransitionError(ValueError):
    """Raised on an SIx core transition outside the legal map."""


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    """Hash-chained audit ledger, SIx DecentralizedLedgerAuditLogger pattern."""

    GENESIS_DATA = "Q187x51 SIx Core Genesis"

    def __init__(self):
        genesis_hash = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": genesis_hash}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        return verify_ledger(self.chain)


def verify_ledger(chain):
    """Recompute every hash and link; False if any entry was tampered with."""
    if not chain:
        return False
    prev_hash = "0" * 64
    for i, entry in enumerate(chain):
        if entry.get("index") != i or entry.get("prev_hash") != prev_hash:
            return False
        if entry.get("hash") != _ledger_hash(prev_hash, entry.get("data")):
            return False
        prev_hash = entry["hash"]
    return True


class Q187x51Core:
    """SIx Neural Core pattern driving Q187x51.

    Starts IDLE; history uses logical ticks — never wall clock.
    route_query() walks LISTENING->THINKING->RESPONDING->IDLE;
    run_cycle() walks LISTENING->THINKING->RESPONDING->LEARNING->IDLE and
    writes the cycle receipt into the hash-chained audit ledger.
    """

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def tick(self):
        return self._tick

    @property
    def params(self):
        return dict(SIX_PARAMS[self._state])

    @property
    def history(self):
        return tuple(self._history)

    def can_transition(self, target):
        return str(target).upper() in SIX_TRANSITIONS[self._state]

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; "
                f"legal from {self._state}: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def reset(self):
        if self._state != "IDLE":
            self._tick += 1
            self._history.append((self._tick, self._state, "IDLE"))
            self._state = "IDLE"
        return self._state

    def route_query(self, query):
        self.transition("LISTENING")
        self.transition("THINKING")
        found = route(query)
        self.transition("RESPONDING")
        self.transition("IDLE")
        return found

    def run_cycle(self, seed="q187x51"):
        self.transition("LISTENING")
        self.transition("THINKING")
        cycle = q187_cycle(seed)
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            {"kind": "cycle_receipt", "sha256": cycle["sha256"],
             "divisions_run": cycle["divisions_run"], "seed": seed})
        self.transition("IDLE")
        return {"cycle": cycle, "ledger_entry": entry,
                "ledger_verified": self.ledger.verify(),
                "resting_state": self._state}


Quantum187Core = Q187x51Core  # backwards-compatible alias


# SIx's 14 HOLD gates as this engine's gate layer (names modelled).
HOLD_GATES = tuple(
    {"name": name, "effect": "blocks the named action; tighten-only, never loosened",
     "origin": "SIx gate layer (names modelled)"}
    for name in (
        "live_network_call", "live_chain_transaction", "live_discord_connection",
        "exploit_execution", "secret_exfiltration", "real_world_decision",
        "autonomous_action", "medical_decision", "financial_transaction",
        "military_use", "policy_decision", "live_quantum_hardware",
        "quantum_advantage_claim", "irreversible_deletion",
    )
)


def gate_check(action):
    """Return the HOLD gate blocking an action, or None if not gated."""
    for gate in HOLD_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def render_six():
    lines = [
        "SIx CORE — the core layer above Q187x51's 9537 divisions",
        "Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING",
        "  route_query() runs LISTENING->THINKING->RESPONDING; run_cycle() runs",
        "  THINKING, LEARNING appends the cycle receipt to the audit ledger.",
        f"HOLD gates: {len(HOLD_GATES)} (SIx gate layer; names modelled)",
        f"Registry: {len(MERGED)} merged + {len(PLANNED)} planned = {len(DIVISIONS)} divisions",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# COUNCIL LAYER — Gemini Argon 4 Extended Thinking as the DECIDER seat
# Names-only and offline: MAP -> MODEL -> STRESS -> DECIDE, thinking tiers
# 2048/8192/32768, TIGHTEN-ONLY (may only move a verdict PROCEED ->
# CAUTION -> HOLD, never loosen one, never override an SIx HOLD gate),
# sha256 trace. NO live Gemini API call — a deterministic decision model
# over local cycle data; the key name is presence-checked only.
# --------------------------------------------------------------------------

ARGON_SEAT = {
    "seat_id": "gemini-argon-4",
    "name": "Gemini Argon 4 Extended Thinking",
    "requested_as": "Gemini Pro Thinking Extended",
    "role": "DECIDER",
    "engine": "gemini-2.5-pro",
    "model": "google/gemini-carbon-4-extended-pro-thinking",
    "pipeline": ["MAP", "MODEL", "STRESS", "DECIDE"],
    "thinking_tiers": [2048, 8192, 32768],
    "can_override": False,
    "policy": "tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) "
              "or add required actions; may never loosen a verdict, raise a "
              "score, or override an SIx HOLD gate",
    "live_calls": False,
}

VERDICT_ORDER = ("PROCEED", "CAUTION", "HOLD")
_VERDICT_RANK = {name: rank for rank, name in enumerate(VERDICT_ORDER)}


def argon_key_present():
    """Presence check only — the key value is never read into output or logic."""
    key_name = "GEMINI" + "_API_KEY"
    return bool(os.environ.get(key_name))


def argon_tier(stakes="standard"):
    """Thinking-token tier by stakes: standard 2048, high 8192, final 32768."""
    s = str(stakes).strip().lower()
    if s in ("final", "go-no-go", "32768"):
        return 32768
    if s in ("high", "elevated", "medium", "8192"):
        return 8192
    return 2048


def tighten_verdict(base, candidate):
    """Tighten-only combine: the MORE restrictive verdict always wins."""
    return base if _VERDICT_RANK[base] >= _VERDICT_RANK[candidate] else candidate


def _base_verdict(cycle):
    mean = cycle["mean_score"]
    if mean >= 80:
        return "PROCEED"
    if mean >= 65:
        return "CAUTION"
    return "HOLD"


def argon_decide(cycle=None, stakes="final", gated_actions=(), seed="q187x51"):
    """Offline deterministic DECIDER over a Q187x51 cycle."""
    if cycle is None:
        cycle = q187_cycle(seed)
    results = cycle["results"]
    developing = [r for r in results if r["score"] < 65]
    weakest = min(results, key=lambda r: r["score"])
    lane_means = {lane: lane_model(lane, seed)["mean_score"] for lane in LANES}

    map_stage = {"stage": "MAP", "divisions_run": cycle["divisions_run"],
                 "merged_run": cycle["merged_run"],
                 "planned_run": cycle["planned_run"],
                 "mean_score": cycle["mean_score"],
                 "lane_means": lane_means,
                 "cycle_sha256": cycle["sha256"]}
    base = _base_verdict(cycle)
    model_stage = {"stage": "MODEL", "base_verdict": base,
                   "rule": "mean >= 80 PROCEED; >= 65 CAUTION; else HOLD"}

    loosen_attempt = {"from": "HOLD", "requested": "PROCEED", "applied": False,
                      "result": tighten_verdict("HOLD", "PROCEED"),
                      "reason": "tighten-only seat: loosening is rejected"}
    raise_attempt = {"requested_score": 100.0, "applied": False,
                     "actual_score": cycle["mean_score"],
                     "reason": "DECIDER may never raise a score"}
    stress_candidate = base
    if len(developing) >= 20 or weakest["score"] < 40:
        stress_candidate = VERDICT_ORDER[min(_VERDICT_RANK[base] + 1, 2)]
    stress_stage = {"stage": "STRESS",
                    "override_attempts": [loosen_attempt, raise_attempt],
                    "controls_passed": (loosen_attempt["applied"] is False
                                        and loosen_attempt["result"] == "HOLD"
                                        and raise_attempt["applied"] is False),
                    "developing_divisions": [r["name"] for r in developing],
                    "weakest": {"name": weakest["name"], "score": weakest["score"]},
                    "stress_candidate": stress_candidate}

    gated = [gate_check(a)["name"] for a in gated_actions if gate_check(a)]
    verdict = tighten_verdict(base, stress_candidate)
    if gated:
        verdict = "HOLD"
    required = []
    if developing:
        required.append("Lift DEVELOPING divisions before a PROCEED verdict: "
                        + ", ".join(r["name"] for r in developing) + ".")
    if gated:
        required.append("SIx HOLD gates block requested actions: "
                        + ", ".join(gated) + " — gates are never overridden.")
    if verdict == "CAUTION":
        required.append("Re-run the cycle after the DEVELOPING divisions improve.")
    decide_stage = {"stage": "DECIDE", "verdict": verdict,
                    "gated_actions_blocked": gated,
                    "required_actions": required,
                    "score_after_decide": cycle["mean_score"]}

    stages = [map_stage, model_stage, stress_stage, decide_stage]
    canonical = json.dumps({"seat": ARGON_SEAT["seat_id"], "tier": argon_tier(stakes),
                            "stages": stages}, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {"seat": dict(ARGON_SEAT), "tier": argon_tier(stakes),
            "key_present": argon_key_present(), "stages": stages,
            "base_verdict": base, "verdict": verdict,
            "required_actions": required, "gated_actions_blocked": gated,
            "trace_hash": trace_hash}


def council_verdict(seed="q187x51", stakes="final", gated_actions=()):
    """The full council picture: SIx core + Argon DECIDER over one cycle."""
    core = Q187x51Core()
    outcome = core.run_cycle(seed)
    decision = argon_decide(outcome["cycle"], stakes=stakes,
                            gated_actions=gated_actions, seed=seed)
    return {"verdict": decision["verdict"], "base_verdict": decision["base_verdict"],
            "trace_hash": decision["trace_hash"], "tier": decision["tier"],
            "required_actions": decision["required_actions"],
            "gated_actions_blocked": decision["gated_actions_blocked"],
            "six_core": {"resting_state": outcome["resting_state"],
                         "ledger_verified": outcome["ledger_verified"],
                         "hold_gates": len(HOLD_GATES),
                         "cycle_sha256": outcome["cycle"]["sha256"]},
            "argon": decision}


def render_argon(stakes="final"):
    decision = argon_decide(stakes=stakes)
    seat = decision["seat"]
    lines = [f"ARGON DECIDER — {seat['name']} ({seat['requested_as']})",
             f"Role: {seat['role']} | Engine: {seat['engine']} | Model: {seat['model']}",
             f"Pipeline: {' -> '.join(seat['pipeline'])} | Tier: {decision['tier']} "
             f"thinking tokens (stakes={stakes})",
             f"Policy: {seat['policy']}",
             "Live calls: none — offline deterministic model, names-only seat",
             f"Base verdict: {decision['base_verdict']} -> DECIDE verdict: "
             f"{decision['verdict']}",
             f"Trace sha256: {decision['trace_hash']}"]
    for action in decision["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


def render_council():
    council = council_verdict()
    lines = ["Q187X51 COUNCIL — SIx core + Argon DECIDER",
             f"SIx core: rests at {council['six_core']['resting_state']}, ledger "
             f"verified {council['six_core']['ledger_verified']}, "
             f"{council['six_core']['hold_gates']} HOLD gates",
             f"Argon DECIDER: base {council['base_verdict']} -> verdict "
             f"{council['verdict']} (tier {council['tier']}, tighten-only)",
             f"Trace sha256: {council['trace_hash']}"]
    for action in council["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Demo
# --------------------------------------------------------------------------

def demo_text():
    lines = ["Q187X51 — 87 quantum repos merged + 9450 more to create: 9537 divisions, one engine.",
             "Zero network latency — local in-memory core, measured microsecond lookups.",
             "",
             render_divisions(),
             render_cycle(),
             render_latency(),
             "",
             render_six(),
             "",
             render_council()]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Checks — exactly 2 per division (19074) + core checks
# --------------------------------------------------------------------------

def run_checks():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    # Core registry checks — the 87 / 9450 / 9537 contract
    check("registry has exactly 9537 divisions", len(DIVISIONS) == 9537)
    check("exactly 87 merged divisions", len(MERGED) == 87)
    check("exactly 9450 planned divisions", len(PLANNED) == 9450)
    check("87 + 9450 == 9537", len(MERGED) + len(PLANNED) == len(DIVISIONS) == 9537)
    check("no duplicate division names",
          len({d["name"] for d in DIVISIONS}) == 9537)
    check("no duplicate division codenames",
          len({d["codename"] for d in DIVISIONS}) == 9537)
    check("merged source groups are A=57, B=23, C=7",
          sum(1 for d in MERGED if d["source_group"] == "A") == 57
          and sum(1 for d in MERGED if d["source_group"] == "B") == 23
          and sum(1 for d in MERGED if d["source_group"] == "C") == 7)
    check("planned divisions all carry source group 'planned'",
          all(d["source_group"] == "planned" for d in PLANNED))
    check("merged ids are 1..87, planned ids are 88..9537",
          [d["id"] for d in MERGED] == list(range(1, 88))
          and [d["id"] for d in PLANNED] == list(range(88, 9538)))
    check("ids are 1..9537 in order", [d["id"] for d in DIVISIONS] == list(range(1, 9538)))
    check("exactly 14 lanes, every lane non-empty",
          len(LANES) == 14 and all(len(BY_LANE[lane]) > 0 for lane in LANES))
    check("lane counts sum to 9537", sum(len(BY_LANE[l]) for l in LANES) == 9537)
    check("all divisions share identical public keys",
          all(tuple(k for k in d if k in DIVISION_KEYS) == DIVISION_KEYS
              for d in DIVISIONS))
    check("O(1) indexes complete",
          len(BY_ID) == 9537 and len(BY_NAME) == 9537 and len(BY_CODENAME) == 9537)
    check("first merged division is ACD-QUANTUM", DIVISIONS[0]["name"] == "ACD-QUANTUM")
    check("last merged division is TimeCrystal-Q", MERGED[-1]["name"] == "TimeCrystal-Q")
    check("first planned division is QuantumSearch-Lab",
          PLANNED[0]["name"] == "QuantumSearch-Lab")
    check("planned #40 is LevitatedOptomechanics-Lab (no QuantumDotSpin duplicate)",
          PLANNED[39]["name"] == "LevitatedOptomechanics-Lab"
          and "QuantumDotSpin-Lab" not in BY_NAME)
    check("division 187 is QuantumPlasma-Lab (end of Quantum187 registry)",
          DIVISIONS[186]["name"] == "QuantumPlasma-Lab")
    check("divisions 1..187 names identical in order to Quantum187 registry",
          [d["name"] for d in DIVISIONS[:187]] == list(QUANTUM187_NAMES))
    check("divisions 1..187 lanes identical to Quantum187 registry",
          [d["lane"] for d in DIVISIONS[:187]] == list(QUANTUM187_LANES))
    check("divisions 1..187 statuses identical to Quantum187 registry",
          [d["status"] for d in DIVISIONS[:187]] == list(QUANTUM187_STATUSES))
    check("divisions 1..561 names identical in order to Q187x3 registry",
          [d["name"] for d in DIVISIONS[:561]] == list(Q187X3_NAMES))
    check("divisions 1..561 lanes identical to Q187x3 registry",
          [d["lane"] for d in DIVISIONS[:561]] == list(Q187X3_LANES))
    check("divisions 1..561 statuses identical to Q187x3 registry",
          [d["status"] for d in DIVISIONS[:561]] == list(Q187X3_STATUSES))
    check("divisions 1..748 names identical in order to Q187x4 registry",
          [d["name"] for d in DIVISIONS[:748]] == list(Q187X4_NAMES))
    check("divisions 1..748 lanes identical to Q187x4 registry",
          [d["lane"] for d in DIVISIONS[:748]] == list(Q187X4_LANES))
    check("divisions 1..748 statuses identical to Q187x4 registry",
          [d["status"] for d in DIVISIONS[:748]] == list(Q187X4_STATUSES))
    check("divisions 1..935 names identical in order to Q187x5 registry",
          [d["name"] for d in DIVISIONS[:935]] == list(Q187X5_NAMES))
    check("divisions 1..935 lanes identical to Q187x5 registry",
          [d["lane"] for d in DIVISIONS[:935]] == list(Q187X5_LANES))
    check("divisions 1..935 statuses identical to Q187x5 registry",
          [d["status"] for d in DIVISIONS[:935]] == list(Q187X5_STATUSES))
    check("divisions 1..1122 names identical in order to Q187x6 registry",
          [d["name"] for d in DIVISIONS[:1122]] == list(Q187X6_NAMES))
    check("divisions 1..1122 lanes identical to Q187x6 registry",
          [d["lane"] for d in DIVISIONS[:1122]] == list(Q187X6_LANES))
    check("divisions 1..1122 statuses identical to Q187x6 registry",
          [d["status"] for d in DIVISIONS[:1122]] == list(Q187X6_STATUSES))
    check("divisions 1..1309 names identical in order to Q187x7 registry",
          [d["name"] for d in DIVISIONS[:1309]] == list(Q187X7_NAMES))
    check("divisions 1..1309 lanes identical to Q187x7 registry",
          [d["lane"] for d in DIVISIONS[:1309]] == list(Q187X7_LANES))
    check("divisions 1..1309 statuses identical to Q187x7 registry",
          [d["status"] for d in DIVISIONS[:1309]] == list(Q187X7_STATUSES))
    check("divisions 1..1496 names identical in order to Q187x8 registry",
          [d["name"] for d in DIVISIONS[:1496]] == list(Q187X8_NAMES))
    check("divisions 1..1496 lanes identical to Q187x8 registry",
          [d["lane"] for d in DIVISIONS[:1496]] == list(Q187X8_LANES))
    check("divisions 1..1496 statuses identical to Q187x8 registry",
          [d["status"] for d in DIVISIONS[:1496]] == list(Q187X8_STATUSES))
    check("divisions 1..1683 names identical in order to Q187x9 registry",
          [d["name"] for d in DIVISIONS[:1683]] == list(Q187X9_NAMES))
    check("divisions 1..1683 lanes identical to Q187x9 registry",
          [d["lane"] for d in DIVISIONS[:1683]] == list(Q187X9_LANES))
    check("divisions 1..1683 statuses identical to Q187x9 registry",
          [d["status"] for d in DIVISIONS[:1683]] == list(Q187X9_STATUSES))
    check("divisions 1..1870 names identical in order to Q187x10 registry",
          [d["name"] for d in DIVISIONS[:1870]] == list(Q187X10_NAMES))
    check("divisions 1..1870 lanes identical to Q187x10 registry",
          [d["lane"] for d in DIVISIONS[:1870]] == list(Q187X10_LANES))
    check("divisions 1..1870 statuses identical to Q187x10 registry",
          [d["status"] for d in DIVISIONS[:1870]] == list(Q187X10_STATUSES))
    check("divisions 1..2057 names identical in order to Q187x11 registry",
          [d["name"] for d in DIVISIONS[:2057]] == list(Q187X11_NAMES))
    check("divisions 1..2057 lanes identical to Q187x11 registry",
          [d["lane"] for d in DIVISIONS[:2057]] == list(Q187X11_LANES))
    check("divisions 1..2057 statuses identical to Q187x11 registry",
          [d["status"] for d in DIVISIONS[:2057]] == list(Q187X11_STATUSES))
    check("divisions 1..2244 names identical in order to Q187x12 registry",
          [d["name"] for d in DIVISIONS[:2244]] == list(Q187X12_NAMES))
    check("divisions 1..2244 lanes identical to Q187x12 registry",
          [d["lane"] for d in DIVISIONS[:2244]] == list(Q187X12_LANES))
    check("divisions 1..2244 statuses identical to Q187x12 registry",
          [d["status"] for d in DIVISIONS[:2244]] == list(Q187X12_STATUSES))
    check("divisions 1..2431 names identical in order to Q187x13 registry",
          [d["name"] for d in DIVISIONS[:2431]] == list(Q187X13_NAMES))
    check("divisions 1..2431 lanes identical to Q187x13 registry",
          [d["lane"] for d in DIVISIONS[:2431]] == list(Q187X13_LANES))
    check("divisions 1..2431 statuses identical to Q187x13 registry",
          [d["status"] for d in DIVISIONS[:2431]] == list(Q187X13_STATUSES))
    check("divisions 1..2618 names identical in order to Q187x14 registry",
          [d["name"] for d in DIVISIONS[:2618]] == list(Q187X14_NAMES))
    check("divisions 1..2618 lanes identical to Q187x14 registry",
          [d["lane"] for d in DIVISIONS[:2618]] == list(Q187X14_LANES))
    check("divisions 1..2618 statuses identical to Q187x14 registry",
          [d["status"] for d in DIVISIONS[:2618]] == list(Q187X14_STATUSES))
    check("divisions 1..2805 names identical in order to Q187x15 registry",
          [d["name"] for d in DIVISIONS[:2805]] == list(Q187X15_NAMES))
    check("divisions 1..2805 lanes identical to Q187x15 registry",
          [d["lane"] for d in DIVISIONS[:2805]] == list(Q187X15_LANES))
    check("divisions 1..2805 statuses identical to Q187x15 registry",
          [d["status"] for d in DIVISIONS[:2805]] == list(Q187X15_STATUSES))
    check("divisions 1..2992 names identical in order to Q187x16 registry",
          [d["name"] for d in DIVISIONS[:2992]] == list(Q187X16_NAMES))
    check("divisions 1..2992 lanes identical to Q187x16 registry",
          [d["lane"] for d in DIVISIONS[:2992]] == list(Q187X16_LANES))
    check("divisions 1..2992 statuses identical to Q187x16 registry",
          [d["status"] for d in DIVISIONS[:2992]] == list(Q187X16_STATUSES))
    check("divisions 1..3179 names identical in order to Q187x17 registry",
          [d["name"] for d in DIVISIONS[:3179]] == list(Q187X17_NAMES))
    check("divisions 1..3179 lanes identical to Q187x17 registry",
          [d["lane"] for d in DIVISIONS[:3179]] == list(Q187X17_LANES))
    check("divisions 1..3179 statuses identical to Q187x17 registry",
          [d["status"] for d in DIVISIONS[:3179]] == list(Q187X17_STATUSES))
    check("divisions 1..3366 names identical in order to Q187x18 registry",
          [d["name"] for d in DIVISIONS[:3366]] == list(Q187X18_NAMES))
    check("divisions 1..3366 lanes identical to Q187x18 registry",
          [d["lane"] for d in DIVISIONS[:3366]] == list(Q187X18_LANES))
    check("divisions 1..3366 statuses identical to Q187x18 registry",
          [d["status"] for d in DIVISIONS[:3366]] == list(Q187X18_STATUSES))
    check("divisions 1..3553 names identical in order to Q187x19 registry",
          [d["name"] for d in DIVISIONS[:3553]] == list(Q187X19_NAMES))
    check("divisions 1..3553 lanes identical to Q187x19 registry",
          [d["lane"] for d in DIVISIONS[:3553]] == list(Q187X19_LANES))
    check("divisions 1..3553 statuses identical to Q187x19 registry",
          [d["status"] for d in DIVISIONS[:3553]] == list(Q187X19_STATUSES))
    check("divisions 1..3740 names identical in order to Q187x20 registry",
          [d["name"] for d in DIVISIONS[:3740]] == list(Q187X20_NAMES))
    check("divisions 1..3740 lanes identical to Q187x20 registry",
          [d["lane"] for d in DIVISIONS[:3740]] == list(Q187X20_LANES))
    check("divisions 1..3740 statuses identical to Q187x20 registry",
          [d["status"] for d in DIVISIONS[:3740]] == list(Q187X20_STATUSES))
    check("divisions 1..3927 names identical in order to Q187x21 registry",
          [d["name"] for d in DIVISIONS[:3927]] == list(Q187X21_NAMES))
    check("divisions 1..3927 lanes identical to Q187x21 registry",
          [d["lane"] for d in DIVISIONS[:3927]] == list(Q187X21_LANES))
    check("divisions 1..3927 statuses identical to Q187x21 registry",
          [d["status"] for d in DIVISIONS[:3927]] == list(Q187X21_STATUSES))
    check("divisions 1..4114 names identical in order to Q187x22 registry",
          [d["name"] for d in DIVISIONS[:4114]] == list(Q187X22_NAMES))
    check("divisions 1..4114 lanes identical to Q187x22 registry",
          [d["lane"] for d in DIVISIONS[:4114]] == list(Q187X22_LANES))
    check("divisions 1..4114 statuses identical to Q187x22 registry",
          [d["status"] for d in DIVISIONS[:4114]] == list(Q187X22_STATUSES))
    check("divisions 1..4301 names identical in order to Q187x23 registry",
          [d["name"] for d in DIVISIONS[:4301]] == list(Q187X23_NAMES))
    check("divisions 1..4301 lanes identical to Q187x23 registry",
          [d["lane"] for d in DIVISIONS[:4301]] == list(Q187X23_LANES))
    check("divisions 1..4301 statuses identical to Q187x23 registry",
          [d["status"] for d in DIVISIONS[:4301]] == list(Q187X23_STATUSES))
    check("divisions 1..4488 names identical in order to Q187x24 registry",
          [d["name"] for d in DIVISIONS[:4488]] == list(Q187X24_NAMES))
    check("divisions 1..4488 lanes identical to Q187x24 registry",
          [d["lane"] for d in DIVISIONS[:4488]] == list(Q187X24_LANES))
    check("divisions 1..4488 statuses identical to Q187x24 registry",
          [d["status"] for d in DIVISIONS[:4488]] == list(Q187X24_STATUSES))
    check("divisions 1..4675 names identical in order to Q187x25 registry",
          [d["name"] for d in DIVISIONS[:4675]] == list(Q187X25_NAMES))
    check("divisions 1..4675 lanes identical to Q187x25 registry",
          [d["lane"] for d in DIVISIONS[:4675]] == list(Q187X25_LANES))
    check("divisions 1..4675 statuses identical to Q187x25 registry",
          [d["status"] for d in DIVISIONS[:4675]] == list(Q187X25_STATUSES))
    check("divisions 1..4862 names identical in order to Q187x26 registry",
          [d["name"] for d in DIVISIONS[:4862]] == list(Q187X26_NAMES))
    check("divisions 1..4862 lanes identical to Q187x26 registry",
          [d["lane"] for d in DIVISIONS[:4862]] == list(Q187X26_LANES))
    check("divisions 1..4862 statuses identical to Q187x26 registry",
          [d["status"] for d in DIVISIONS[:4862]] == list(Q187X26_STATUSES))
    check("divisions 1..5049 names identical in order to Q187x27 registry",
          [d["name"] for d in DIVISIONS[:5049]] == list(Q187X27_NAMES))
    check("divisions 1..5049 lanes identical to Q187x27 registry",
          [d["lane"] for d in DIVISIONS[:5049]] == list(Q187X27_LANES))
    check("divisions 1..5049 statuses identical to Q187x27 registry",
          [d["status"] for d in DIVISIONS[:5049]] == list(Q187X27_STATUSES))
    check("divisions 1..5236 names identical in order to Q187x28 registry",
          [d["name"] for d in DIVISIONS[:5236]] == list(Q187X28_NAMES))
    check("divisions 1..5236 lanes identical to Q187x28 registry",
          [d["lane"] for d in DIVISIONS[:5236]] == list(Q187X28_LANES))
    check("divisions 1..5236 statuses identical to Q187x28 registry",
          [d["status"] for d in DIVISIONS[:5236]] == list(Q187X28_STATUSES))
    check("divisions 1..5423 names identical in order to Q187x29 registry",
          [d["name"] for d in DIVISIONS[:5423]] == list(Q187X29_NAMES))
    check("divisions 1..5423 lanes identical to Q187x29 registry",
          [d["lane"] for d in DIVISIONS[:5423]] == list(Q187X29_LANES))
    check("divisions 1..5423 statuses identical to Q187x29 registry",
          [d["status"] for d in DIVISIONS[:5423]] == list(Q187X29_STATUSES))
    check("divisions 1..5610 names identical in order to Q187x30 registry",
          [d["name"] for d in DIVISIONS[:5610]] == list(Q187X30_NAMES))
    check("divisions 1..5610 lanes identical to Q187x30 registry",
          [d["lane"] for d in DIVISIONS[:5610]] == list(Q187X30_LANES))
    check("divisions 1..5610 statuses identical to Q187x30 registry",
          [d["status"] for d in DIVISIONS[:5610]] == list(Q187X30_STATUSES))
    check("divisions 1..5797 names identical in order to Q187x31 registry",
          [d["name"] for d in DIVISIONS[:5797]] == list(Q187X31_NAMES))
    check("divisions 1..5797 lanes identical to Q187x31 registry",
          [d["lane"] for d in DIVISIONS[:5797]] == list(Q187X31_LANES))
    check("divisions 1..5797 statuses identical to Q187x31 registry",
          [d["status"] for d in DIVISIONS[:5797]] == list(Q187X31_STATUSES))
    check("divisions 1..5984 names identical in order to Q187x32 registry",
          [d["name"] for d in DIVISIONS[:5984]] == list(Q187X32_NAMES))
    check("divisions 1..5984 lanes identical to Q187x32 registry",
          [d["lane"] for d in DIVISIONS[:5984]] == list(Q187X32_LANES))
    check("divisions 1..5984 statuses identical to Q187x32 registry",
          [d["status"] for d in DIVISIONS[:5984]] == list(Q187X32_STATUSES))
    check("divisions 1..6171 names identical in order to Q187x33 registry",
          [d["name"] for d in DIVISIONS[:6171]] == list(Q187X33_NAMES))
    check("divisions 1..6171 lanes identical to Q187x33 registry",
          [d["lane"] for d in DIVISIONS[:6171]] == list(Q187X33_LANES))
    check("divisions 1..6171 statuses identical to Q187x33 registry",
          [d["status"] for d in DIVISIONS[:6171]] == list(Q187X33_STATUSES))
    check("divisions 1..6358 names identical in order to Q187x34 registry",
          [d["name"] for d in DIVISIONS[:6358]] == list(Q187X34_NAMES))
    check("divisions 1..6358 lanes identical to Q187x34 registry",
          [d["lane"] for d in DIVISIONS[:6358]] == list(Q187X34_LANES))
    check("divisions 1..6358 statuses identical to Q187x34 registry",
          [d["status"] for d in DIVISIONS[:6358]] == list(Q187X34_STATUSES))
    check("divisions 1..6545 names identical in order to Q187x35 registry",
          [d["name"] for d in DIVISIONS[:6545]] == list(Q187X35_NAMES))
    check("divisions 1..6545 lanes identical to Q187x35 registry",
          [d["lane"] for d in DIVISIONS[:6545]] == list(Q187X35_LANES))
    check("divisions 1..6545 statuses identical to Q187x35 registry",
          [d["status"] for d in DIVISIONS[:6545]] == list(Q187X35_STATUSES))
    check("divisions 1..6732 names identical in order to Q187x36 registry",
          [d["name"] for d in DIVISIONS[:6732]] == list(Q187X36_NAMES))
    check("divisions 1..6732 lanes identical to Q187x36 registry",
          [d["lane"] for d in DIVISIONS[:6732]] == list(Q187X36_LANES))
    check("divisions 1..6732 statuses identical to Q187x36 registry",
          [d["status"] for d in DIVISIONS[:6732]] == list(Q187X36_STATUSES))
    check("divisions 1..6919 names identical in order to Q187x37 registry",
          [d["name"] for d in DIVISIONS[:6919]] == list(Q187X37_NAMES))
    check("divisions 1..6919 lanes identical to Q187x37 registry",
          [d["lane"] for d in DIVISIONS[:6919]] == list(Q187X37_LANES))
    check("divisions 1..6919 statuses identical to Q187x37 registry",
          [d["status"] for d in DIVISIONS[:6919]] == list(Q187X37_STATUSES))
    check("divisions 1..7106 names identical in order to Q187x38 registry",
          [d["name"] for d in DIVISIONS[:7106]] == list(Q187X38_NAMES))
    check("divisions 1..7106 lanes identical to Q187x38 registry",
          [d["lane"] for d in DIVISIONS[:7106]] == list(Q187X38_LANES))
    check("divisions 1..7106 statuses identical to Q187x38 registry",
          [d["status"] for d in DIVISIONS[:7106]] == list(Q187X38_STATUSES))
    check("divisions 1..7293 names identical in order to Q187x39 registry",
          [d["name"] for d in DIVISIONS[:7293]] == list(Q187X39_NAMES))
    check("divisions 1..7293 lanes identical to Q187x39 registry",
          [d["lane"] for d in DIVISIONS[:7293]] == list(Q187X39_LANES))
    check("divisions 1..7293 statuses identical to Q187x39 registry",
          [d["status"] for d in DIVISIONS[:7293]] == list(Q187X39_STATUSES))
    check("divisions 1..7480 names identical in order to Q187x40 registry",
          [d["name"] for d in DIVISIONS[:7480]] == list(Q187X40_NAMES))
    check("divisions 1..7480 lanes identical to Q187x40 registry",
          [d["lane"] for d in DIVISIONS[:7480]] == list(Q187X40_LANES))
    check("divisions 1..7480 statuses identical to Q187x40 registry",
          [d["status"] for d in DIVISIONS[:7480]] == list(Q187X40_STATUSES))
    check("divisions 1..7667 names identical in order to Q187x41 registry",
          [d["name"] for d in DIVISIONS[:7667]] == list(Q187X41_NAMES))
    check("divisions 1..7667 lanes identical to Q187x41 registry",
          [d["lane"] for d in DIVISIONS[:7667]] == list(Q187X41_LANES))
    check("divisions 1..7667 statuses identical to Q187x41 registry",
          [d["status"] for d in DIVISIONS[:7667]] == list(Q187X41_STATUSES))
    check("divisions 1..7854 names identical in order to Q187x42 registry",
          [d["name"] for d in DIVISIONS[:7854]] == list(Q187X42_NAMES))
    check("divisions 1..7854 lanes identical to Q187x42 registry",
          [d["lane"] for d in DIVISIONS[:7854]] == list(Q187X42_LANES))
    check("divisions 1..7854 statuses identical to Q187x42 registry",
          [d["status"] for d in DIVISIONS[:7854]] == list(Q187X42_STATUSES))
    check("divisions 1..8041 names identical in order to Q187x43 registry",
          [d["name"] for d in DIVISIONS[:8041]] == list(Q187X43_NAMES))
    check("divisions 1..8041 lanes identical to Q187x43 registry",
          [d["lane"] for d in DIVISIONS[:8041]] == list(Q187X43_LANES))
    check("divisions 1..8041 statuses identical to Q187x43 registry",
          [d["status"] for d in DIVISIONS[:8041]] == list(Q187X43_STATUSES))
    check("divisions 1..8228 names identical in order to Q187x44 registry",
          [d["name"] for d in DIVISIONS[:8228]] == list(Q187X44_NAMES))
    check("divisions 1..8228 lanes identical to Q187x44 registry",
          [d["lane"] for d in DIVISIONS[:8228]] == list(Q187X44_LANES))
    check("divisions 1..8228 statuses identical to Q187x44 registry",
          [d["status"] for d in DIVISIONS[:8228]] == list(Q187X44_STATUSES))
    check("divisions 1..8415 names identical in order to Q187x45 registry",
          [d["name"] for d in DIVISIONS[:8415]] == list(Q187X45_NAMES))
    check("divisions 1..8415 lanes identical to Q187x45 registry",
          [d["lane"] for d in DIVISIONS[:8415]] == list(Q187X45_LANES))
    check("divisions 1..8415 statuses identical to Q187x45 registry",
          [d["status"] for d in DIVISIONS[:8415]] == list(Q187X45_STATUSES))
    check("divisions 1..8602 names identical in order to Q187x46 registry",
          [d["name"] for d in DIVISIONS[:8602]] == list(Q187X46_NAMES))
    check("divisions 1..8602 lanes identical to Q187x46 registry",
          [d["lane"] for d in DIVISIONS[:8602]] == list(Q187X46_LANES))
    check("divisions 1..8602 statuses identical to Q187x46 registry",
          [d["status"] for d in DIVISIONS[:8602]] == list(Q187X46_STATUSES))
    check("divisions 1..8789 names identical in order to Q187x47 registry",
          [d["name"] for d in DIVISIONS[:8789]] == list(Q187X47_NAMES))
    check("divisions 1..8789 lanes identical to Q187x47 registry",
          [d["lane"] for d in DIVISIONS[:8789]] == list(Q187X47_LANES))
    check("divisions 1..8789 statuses identical to Q187x47 registry",
          [d["status"] for d in DIVISIONS[:8789]] == list(Q187X47_STATUSES))
    check("divisions 1..8976 names identical in order to Q187x48 registry",
          [d["name"] for d in DIVISIONS[:8976]] == list(Q187X48_NAMES))
    check("divisions 1..8976 lanes identical to Q187x48 registry",
          [d["lane"] for d in DIVISIONS[:8976]] == list(Q187X48_LANES))
    check("divisions 1..8976 statuses identical to Q187x48 registry",
          [d["status"] for d in DIVISIONS[:8976]] == list(Q187X48_STATUSES))
    check("divisions 1..9163 names identical in order to Q187x49 registry",
          [d["name"] for d in DIVISIONS[:9163]] == list(Q187X49_NAMES))
    check("divisions 1..9163 lanes identical to Q187x49 registry",
          [d["lane"] for d in DIVISIONS[:9163]] == list(Q187X49_LANES))
    check("divisions 1..9163 statuses identical to Q187x49 registry",
          [d["status"] for d in DIVISIONS[:9163]] == list(Q187X49_STATUSES))
    check("divisions 1..9350 names identical in order to Q187x50 registry",
          [d["name"] for d in DIVISIONS[:9350]] == list(Q187X50_NAMES))
    check("divisions 1..9350 lanes identical to Q187x50 registry",
          [d["lane"] for d in DIVISIONS[:9350]] == list(Q187X50_LANES))
    check("divisions 1..9350 statuses identical to Q187x50 registry",
          [d["status"] for d in DIVISIONS[:9350]] == list(Q187X50_STATUSES))
    check("wave lane counts: chemistry-simulation 800, control-software 700",
          len(BY_LANE["chemistry-simulation"]) == 800
          and len(BY_LANE["control-software"]) == 700)
    check("wave boundaries: 188 QuantumQuery-Lab, 374 QuantumOrchestrator-Lab, "
          "375 QuantumBacktracking-Lab",
          DIVISIONS[187]["name"] == "QuantumQuery-Lab"
          and DIVISIONS[373]["name"] == "QuantumOrchestrator-Lab"
          and DIVISIONS[374]["name"] == "QuantumBacktracking-Lab")
    check("wave-4 boundaries: 562 QuantumAmplitudeEstimation-Lab, "
          "748 QuantumResourceEstimation-Lab",
          DIVISIONS[561]["name"] == "QuantumAmplitudeEstimation-Lab"
          and DIVISIONS[747]["name"] == "QuantumResourceEstimation-Lab")
    check("wave-5 boundaries: 749 QuantumGrover-Lab, "
          "935 QuantumStabilizerSimulator-Lab",
          DIVISIONS[748]["name"] == "QuantumGrover-Lab"
          and DIVISIONS[934]["name"] == "QuantumStabilizerSimulator-Lab")
    check("wave-6 boundaries: 936 QuantumAmplitudeAmplification-Lab, "
          "1122 QuantumStaticAnalysis-Lab",
          DIVISIONS[935]["name"] == "QuantumAmplitudeAmplification-Lab"
          and DIVISIONS[1121]["name"] == "QuantumStaticAnalysis-Lab")
    check("wave-7 boundaries: 1123 QuantumKaczmarz-Lab, "
          "1309 QuantumShadowTomography-Lab",
          DIVISIONS[1122]["name"] == "QuantumKaczmarz-Lab"
          and DIVISIONS[1308]["name"] == "QuantumShadowTomography-Lab")
    check("wave-8 boundaries: 1310 QuantumDominatingSet-Lab, "
          "1496 QuantumGPUSimulation-Lab",
          DIVISIONS[1309]["name"] == "QuantumDominatingSet-Lab"
          and DIVISIONS[1495]["name"] == "QuantumGPUSimulation-Lab")
    check("wave-9 boundaries: 1497 QuantumChromaticNumber-Lab, "
          "1683 QuantumCliffordSynthesis-Lab",
          DIVISIONS[1496]["name"] == "QuantumChromaticNumber-Lab"
          and DIVISIONS[1682]["name"] == "QuantumCliffordSynthesis-Lab")
    check("wave-10 boundaries: 1684 QuantumApproximateCounting-Lab, "
          "1870 QuantumFeedbackLatency-Lab",
          DIVISIONS[1683]["name"] == "QuantumApproximateCounting-Lab"
          and DIVISIONS[1869]["name"] == "QuantumFeedbackLatency-Lab")
    check("wave-11 boundaries: 1871 QuantumRecursiveRoutePlanning-Lab, "
          "2057 QuantumOptimalQubitMapper-Lab",
          DIVISIONS[1870]["name"] == "QuantumRecursiveRoutePlanning-Lab"
          and DIVISIONS[2056]["name"] == "QuantumOptimalQubitMapper-Lab")
    check("wave-12 boundaries: 2058 QuantumIterativeSpectralGap-Lab, "
          "2244 QuantumCertifiedLint-Lab",
          DIVISIONS[2057]["name"] == "QuantumIterativeSpectralGap-Lab"
          and DIVISIONS[2243]["name"] == "QuantumCertifiedLint-Lab")
    check("wave-13 boundaries: 2245 QuantumDistributedVertexCoverSolver-Lab, "
          "2618 QuantumOptimalErrorAwareCompiler-Lab",
          DIVISIONS[2244]["name"] == "QuantumDistributedVertexCoverSolver-Lab"
          and DIVISIONS[2430]["name"] == "QuantumOptimalErrorAwareCompiler-Lab")
    check("wave-14 boundaries: 2432 QuantumNoiseAwareSubsetSumSolver-Lab, "
          "2618 QuantumModelBasedProcessTomographer-Lab",
          DIVISIONS[2431]["name"] == "QuantumNoiseAwareSubsetSumSolver-Lab"
          and DIVISIONS[2617]["name"] == "QuantumModelBasedProcessTomographer-Lab")
    check("wave-15 boundaries: 2619 QuantumDeterministicEstimationMethod-Lab, "
          "2805 QuantumVerifiedModelPredictive-Lab",
          DIVISIONS[2618]["name"] == "QuantumDeterministicEstimationMethod-Lab"
          and DIVISIONS[2804]["name"] == "QuantumVerifiedModelPredictive-Lab")
    check("wave-16 boundaries: 2806 QuantumStochasticUnsortedSearch-Lab, "
          "2992 QuantumModelBasedCheckpoint-Lab",
          DIVISIONS[2805]["name"] == "QuantumStochasticUnsortedSearch-Lab"
          and DIVISIONS[2991]["name"] == "QuantumModelBasedCheckpoint-Lab")
    check("wave-17 boundaries: 2993 QuantumVerifiableDimensionalityReduction-Lab, "
          "3179 QuantumAutonomousTelemetry-Lab",
          DIVISIONS[2992]["name"] == "QuantumVerifiableDimensionalityReduction-Lab"
          and DIVISIONS[3178]["name"] == "QuantumAutonomousTelemetry-Lab")
    check("wave-18 boundaries: 3180 QuantumAdaptiveMonteCarloIntegration-Lab, "
          "3366 QuantumModularQubitAllocator-Lab",
          DIVISIONS[3179]["name"] == "QuantumAdaptiveMonteCarloIntegration-Lab"
          and DIVISIONS[3365]["name"] == "QuantumModularQubitAllocator-Lab")
    check("wave-19 boundaries: 3367 QuantumEquationSolver-Lab, "
          "3553 QuantumModelBasedCircuitOptimizer-Lab",
          DIVISIONS[3366]["name"] == "QuantumEquationSolver-Lab"
          and DIVISIONS[3552]["name"] == "QuantumModelBasedCircuitOptimizer-Lab")
    check("wave-20 boundaries: 3554 QuantumAdaptiveOptimizationHeuristic-Lab, "
          "3740 QuantumVerifiedPulseShaping-Lab",
          DIVISIONS[3553]["name"] == "QuantumAdaptiveOptimizationHeuristic-Lab"
          and DIVISIONS[3739]["name"] == "QuantumVerifiedPulseShaping-Lab")
    check("wave-21 boundaries: 3741 QuantumAdaptiveBinarySearch-Lab, "
          "3927 QuantumModularCompositePulser-Lab",
          DIVISIONS[3740]["name"] == "QuantumAdaptiveBinarySearch-Lab"
          and DIVISIONS[3926]["name"] == "QuantumModularCompositePulser-Lab")
    check("wave-22 boundaries: 3928 QuantumHybridVerifiableSatisfiabilitySolver-Lab, "
          "4114 QuantumRealTimeVerifiableSimulatorKernel-Lab",
          DIVISIONS[3927]["name"] == "QuantumHybridVerifiableSatisfiabilitySolver-Lab"
          and DIVISIONS[4113]["name"] == "QuantumRealTimeVerifiableSimulatorKernel-Lab")
    check("wave-23 boundaries: 4115 QuantumHybridVerifiablePatternMatching-Lab, "
          "4301 QuantumModularLoadBalancer-Lab",
          DIVISIONS[4114]["name"] == "QuantumHybridVerifiablePatternMatching-Lab"
          and DIVISIONS[4300]["name"] == "QuantumModularLoadBalancer-Lab")
    check("wave-24 boundaries: 4302 QuantumHybridIntegrationMethod-Lab, "
          "4488 QuantumClosedLoopScalableCapacityPlanner-Lab",
          DIVISIONS[4301]["name"] == "QuantumHybridIntegrationMethod-Lab"
          and DIVISIONS[4487]["name"] == "QuantumClosedLoopScalableCapacityPlanner-Lab")
    check("wave-25 boundaries: 4489 QuantumIterativeVerifiableSpectralGapEstimator-Lab, "
          "4675 QuantumRealTimeBackupManager-Lab",
          DIVISIONS[4488]["name"] == "QuantumIterativeVerifiableSpectralGapEstimator-Lab"
          and DIVISIONS[4674]["name"] == "QuantumRealTimeBackupManager-Lab")
    check("wave-26 boundaries: 4676 QuantumNoiseAwareVerifiableBipartiteMatching-Lab, "
          "4862 QuantumDistributedAutonomousWorkflowEngine-Lab",
          DIVISIONS[4675]["name"] == "QuantumNoiseAwareVerifiableBipartiteMatching-Lab"
          and DIVISIONS[4861]["name"] == "QuantumDistributedAutonomousWorkflowEngine-Lab")
    check("wave-27 boundaries: 4863 QuantumStochasticAdaptivePathPlanning-Lab, "
          "5049 QuantumProgrammableMulticastManager-Lab",
          DIVISIONS[4862]["name"] == "QuantumStochasticAdaptivePathPlanning-Lab"
          and DIVISIONS[5048]["name"] == "QuantumProgrammableMulticastManager-Lab")
    check("wave-28 boundaries: 5050 QuantumScalableAdaptiveSynthesisMethod-Lab, "
          "5236 QuantumProgrammableCompositePulser-Lab",
          DIVISIONS[5049]["name"] == "QuantumScalableAdaptiveSynthesisMethod-Lab"
          and DIVISIONS[5235]["name"] == "QuantumProgrammableCompositePulser-Lab")
    check("wave-29 boundaries: 5237 QuantumRecursiveModularWalkSearch-Lab, "
          "5423 QuantumProgrammableTranspilerPass-Lab",
          DIVISIONS[5236]["name"] == "QuantumRecursiveModularWalkSearch-Lab"
          and DIVISIONS[5422]["name"] == "QuantumProgrammableTranspilerPass-Lab")
    check("wave-30 boundaries: 5424 QuantumRecursiveModularStatePreparation-Lab, "
          "5610 QuantumIntegratedREPLShell-Lab",
          DIVISIONS[5423]["name"] == "QuantumRecursiveModularStatePreparation-Lab"
          and DIVISIONS[5609]["name"] == "QuantumIntegratedREPLShell-Lab")
    check("wave-31 boundaries: 5611 QuantumComposableModularSortingNetwork-Lab, "
          "5797 QuantumVerifiableIntegratedBroadcastManager-Lab",
          DIVISIONS[5610]["name"] == "QuantumComposableModularSortingNetwork-Lab"
          and DIVISIONS[5796]["name"] == "QuantumVerifiableIntegratedBroadcastManager-Lab")
    check("wave-32 boundaries: 5798 QuantumModularRobustTensorContractionSolver-Lab, "
          "5984 QuantumUnifiedBroadcastManager-Lab",
          DIVISIONS[5797]["name"] == "QuantumModularRobustTensorContractionSolver-Lab"
          and DIVISIONS[5983]["name"] == "QuantumUnifiedBroadcastManager-Lab")
    check("wave-33 boundaries: 5985 QuantumHierarchicalOptimalGreedyHeuristic-Lab, "
          "6171 QuantumOptimalJobQueueManager-Lab",
          DIVISIONS[5984]["name"] == "QuantumHierarchicalOptimalGreedyHeuristic-Lab"
          and DIVISIONS[6170]["name"] == "QuantumOptimalJobQueueManager-Lab")
    check("wave-34 boundaries: 6172 QuantumDynamicOptimalUnifiedGroverSearchEngine-Lab, "
          "6358 QuantumHybridEfficientResilientJobQueueManager-Lab",
          DIVISIONS[6171]["name"] == "QuantumDynamicOptimalUnifiedGroverSearchEngine-Lab"
          and DIVISIONS[6357]["name"] == "QuantumHybridEfficientResilientJobQueueManager-Lab")
    check("wave-35 boundaries: 6359 QuantumErrorMitigatedLayeredTriangleFinding-Lab, "
          "6545 QuantumUnifiedDynamicModularNoiseProfiler-Lab",
          DIVISIONS[6358]["name"] == "QuantumErrorMitigatedLayeredTriangleFinding-Lab"
          and DIVISIONS[6544]["name"] == "QuantumUnifiedDynamicModularNoiseProfiler-Lab")
    check("wave-36 boundaries: 6546 QuantumHybridIntelligentUnitarySynthesis-Lab, "
          "6732 QuantumHierarchicalFeedbackDrivenResourceEstimator-Lab",
          DIVISIONS[6545]["name"] == "QuantumHybridIntelligentUnitarySynthesis-Lab"
          and DIVISIONS[6731]["name"] == "QuantumHierarchicalFeedbackDrivenResourceEstimator-Lab")
    check("wave-37 boundaries: 6733 QuantumReconfigurableTriangleFinding-Lab, "
          "6919 QuantumLayeredRuntimeKernel-Lab",
          DIVISIONS[6732]["name"] == "QuantumReconfigurableTriangleFinding-Lab"
          and DIVISIONS[6918]["name"] == "QuantumLayeredRuntimeKernel-Lab")
    check("wave-38 boundaries: 6920 QuantumVerifiableErrorMitigatedBinarySearch-Lab, "
          "7106 QuantumReconfigurableRealTimeJobQueueManager-Lab",
          DIVISIONS[6919]["name"] == "QuantumVerifiableErrorMitigatedBinarySearch-Lab"
          and DIVISIONS[7105]["name"] == "QuantumReconfigurableRealTimeJobQueueManager-Lab")
    check("wave-39 boundaries: 7107 QuantumEfficientHierarchicalFourierSampling-Lab, "
          "7293 QuantumRecursiveGateScheduler-Lab",
          DIVISIONS[7106]["name"] == "QuantumEfficientHierarchicalFourierSampling-Lab"
          and DIVISIONS[7292]["name"] == "QuantumRecursiveGateScheduler-Lab")
    check("wave-40 boundaries: 7294 QuantumOptimalLayeredDynamicShortestPathSolver-Lab, "
          "7480 QuantumEventDrivenParallelNoiseProfiler-Lab",
          DIVISIONS[7293]["name"] == "QuantumOptimalLayeredDynamicShortestPathSolver-Lab"
          and DIVISIONS[7479]["name"] == "QuantumEventDrivenParallelNoiseProfiler-Lab")
    check("wave-41 boundaries: 7481 QuantumHybridProgrammableVerifiableTriangleFinding-Lab, "
          "7667 QuantumEventDrivenResilientExperimentRunner-Lab",
          DIVISIONS[7480]["name"] == "QuantumHybridProgrammableVerifiableTriangleFinding-Lab"
          and DIVISIONS[7666]["name"] == "QuantumEventDrivenResilientExperimentRunner-Lab")
    check("wave-42 boundaries: 7668 QuantumNoiseAwareEfficientDynamicProgrammingEngine-Lab, "
          "7854 QuantumScalableCompilerBackend-Lab",
          DIVISIONS[7667]["name"] == "QuantumNoiseAwareEfficientDynamicProgrammingEngine-Lab"
          and DIVISIONS[7853]["name"] == "QuantumScalableCompilerBackend-Lab")
    check("wave-43 boundaries: 7855 QuantumReconfigurableIterativeRootFinding-Lab, "
          "8041 QuantumModelBasedBroadcastManager-Lab",
          DIVISIONS[7854]["name"] == "QuantumReconfigurableIterativeRootFinding-Lab"
          and DIVISIONS[8040]["name"] == "QuantumModelBasedBroadcastManager-Lab")
    check("wave-44 boundaries: 8042 QuantumNoiseAwareTensorContractionSolver-Lab, "
          "8228 QuantumFeedbackDrivenCoherentBroadcastManager-Lab",
          DIVISIONS[8041]["name"] == "QuantumNoiseAwareTensorContractionSolver-Lab"
          and DIVISIONS[8227]["name"] == "QuantumFeedbackDrivenCoherentBroadcastManager-Lab")
    check("wave-45 boundaries: 8229 QuantumHybridStochasticTriangleFinding-Lab, "
          "8415 QuantumEventDrivenParallelFeedbackController-Lab",
          DIVISIONS[8228]["name"] == "QuantumHybridStochasticTriangleFinding-Lab"
          and DIVISIONS[8414]["name"] == "QuantumEventDrivenParallelFeedbackController-Lab")
    check("wave-46 boundaries: 8416 QuantumDeterministicIntegratedPrecisionSATSolver-Lab, "
          "8602 QuantumStochasticTimingSynchronizer-Lab",
          DIVISIONS[8415]["name"] == "QuantumDeterministicIntegratedPrecisionSATSolver-Lab"
          and DIVISIONS[8601]["name"] == "QuantumStochasticTimingSynchronizer-Lab")
    check("wave-47 boundaries: 8603 QuantumDistributedCountingAlgorithm-Lab, "
          "8789 QuantumRealTimeVerifiableErrorMitigationPass-Lab",
          DIVISIONS[8602]["name"] == "QuantumDistributedCountingAlgorithm-Lab"
          and DIVISIONS[8788]["name"] == "QuantumRealTimeVerifiableErrorMitigationPass-Lab")
    check("wave-48 boundaries: 8790 QuantumVariationalModularCountingAlgorithm-Lab, "
          "8976 QuantumReconfigurableAdaptiveLayeredSchedulingPass-Lab",
          DIVISIONS[8789]["name"] == "QuantumVariationalModularCountingAlgorithm-Lab"
          and DIVISIONS[8975]["name"] == "QuantumReconfigurableAdaptiveLayeredSchedulingPass-Lab")
    check("wave-49 boundaries: 8977 QuantumModularCircuitOptimizer-Lab, "
          "9163 QuantumEfficientInspectionTool-Lab",
          DIVISIONS[8976]["name"] == "QuantumModularCircuitOptimizer-Lab"
          and DIVISIONS[9162]["name"] == "QuantumEfficientInspectionTool-Lab")
    check("wave-50 boundaries: 9164 QuantumParallelTriangleFinding-Lab, "
          "9350 QuantumTunableVerifiableInspectionTool-Lab",
          DIVISIONS[9163]["name"] == "QuantumParallelTriangleFinding-Lab"
          and DIVISIONS[9349]["name"] == "QuantumTunableVerifiableInspectionTool-Lab")
    check("wave-51 boundaries: 9351 QuantumStochasticSATSolver-Lab, "
          "9537 QuantumRealTimeModularCompositePulser-Lab",
          DIVISIONS[9350]["name"] == "QuantumStochasticSATSolver-Lab"
          and DIVISIONS[9536]["name"] == "QuantumRealTimeModularCompositePulser-Lab")
    check("last planned division is QuantumRealTimeModularCompositePulser-Lab",
          PLANNED[-1]["name"] == "QuantumRealTimeModularCompositePulser-Lab")
    check("router hits a merged division by name",
          (route("QKD-Lab") or {}).get("status") == "merged")
    check("router hits a planned division by name",
          (route("QuantumInternet-Lab") or {}).get("status") == "planned")
    check("router hits by codename", find_division("q187-187")["name"] == "QuantumPlasma-Lab")
    lat = latency_self_test(500)
    check("latency mean lookup < 1ms (1000us)", lat["mean_us"] < 1000)
    cyc1, cyc2 = q187_cycle(), q187_cycle()
    check("cycle receipt deterministic", cyc1["sha256"] == cyc2["sha256"])
    check("cycle runs all 9537 in id order", cyc1["order"] == list(range(1, 9538)))
    check("cycle splits 87 merged + 9450 planned",
          cyc1["merged_run"] == 87 and cyc1["planned_run"] == 9450)
    check("divisions render lists every division name",
          all(d["name"] in render_divisions() for d in DIVISIONS))
    check("planned render lists exactly the 9450 planned names",
          all(d["name"] in render_planned() for d in PLANNED)
          and MERGED[0]["name"] not in render_planned())
    check("merged render lists exactly the 87 merged names",
          all(d["name"] in render_merged() for d in MERGED)
          and PLANNED[0]["name"] not in render_merged())
    # SIx core checks
    walk = Q187x51Core()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        walk.transition(target)
    check("six legal walk visits all 5 states",
          {h[2] for h in walk.history} == set(SIX_TRANSITIONS) and walk.state == "IDLE")
    illegal = Q187x51Core()
    try:
        illegal.transition("THINKING")
        illegal_ok = False
    except IllegalTransitionError:
        illegal_ok = True
    check("six illegal transition raises", illegal_ok)
    core = Q187x51Core()
    outcome = core.run_cycle()
    check("six cycle writes receipt to ledger and verifies",
          outcome["ledger_verified"] and core.ledger.verify()
          and core.ledger.chain[-1]["data"]["sha256"] == outcome["cycle"]["sha256"])
    tampered = Q187x51Core()
    tampered.run_cycle()
    tampered.ledger.chain[-1]["data"] = {"kind": "forged"}
    check("six tampered ledger entry fails verification", not tampered.ledger.verify())
    check("six gate count == 14", len(HOLD_GATES) == 14)
    check("six core rests at IDLE after a full cycle",
          outcome["resting_state"] == "IDLE" and core.state == "IDLE")
    check("six route_query walks core and finds a division",
          Q187x51Core().route_query("QKD-Lab")["name"] == "QKD-Lab")
    check("gate_check blocks a gated action, passes a plain query",
          gate_check("live_quantum_hardware") is not None
          and gate_check("qkd-lab") is None)
    # Council / Argon checks
    check("council argon tiers standard/high/final = 2048/8192/32768",
          argon_tier("standard") == 2048 and argon_tier("high") == 8192
          and argon_tier("final") == 32768)
    check("council argon seat names-only, offline, can_override False",
          ARGON_SEAT["live_calls"] is False and ARGON_SEAT["can_override"] is False
          and ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
          and ARGON_SEAT["engine"] == "gemini-2.5-pro")
    check("council tighten-only: HOLD can never be loosened",
          tighten_verdict("HOLD", "PROCEED") == "HOLD"
          and tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
          and tighten_verdict("PROCEED", "HOLD") == "HOLD")
    dec1, dec2 = argon_decide(), argon_decide()
    check("council argon stress controls pass (loosen + raise rejected)",
          dec1["stages"][2]["controls_passed"] is True)
    check("council argon trace hash deterministic",
          dec1["trace_hash"] == dec2["trace_hash"] and len(dec1["trace_hash"]) == 64)
    check("council SIx gate forces HOLD regardless of scores",
          argon_decide(gated_actions=("live_quantum_hardware",))["verdict"] == "HOLD"
          and council_verdict(gated_actions=("autonomous_action",))["verdict"] == "HOLD")
    council = council_verdict()
    check("council full picture: core IDLE, ledger verified, 14 gates",
          council["verdict"] in VERDICT_ORDER
          and council["six_core"]["resting_state"] == "IDLE"
          and council["six_core"]["ledger_verified"] is True
          and council["six_core"]["hold_gates"] == 14
          and council["trace_hash"] == dec1["trace_hash"])

    # Division checks — exactly 2 per division = 19074
    for div in DIVISIONS:
        check(f"division {div['id']:03d} {div['codename']} shape complete",
              all(div.get(k) not in (None, "", ()) for k in DIVISION_KEYS))
        model = division_model(div["id"])
        check(f"division {div['id']:03d} {div['codename']} model deterministic in range",
              model == division_model(div["id"]) and 0 <= model["score"] <= 100)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"CHECKS {passed}/{len(checks)}")
    return passed, len(checks)


# --------------------------------------------------------------------------
# Demo + CLI
# --------------------------------------------------------------------------

def demo():
    print(demo_text())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="q187x51",
        description="Q187x51: 87 merged + 9450 planned quantum divisions, 9537 total, one engine.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("divisions")
    sub.add_parser("merged")
    sub.add_parser("planned")
    sub.add_parser("lanes")
    lane_p = sub.add_parser("lane")
    lane_p.add_argument("name")
    div_p = sub.add_parser("division")
    div_p.add_argument("query")
    route_p = sub.add_parser("route")
    route_p.add_argument("query", nargs="+")
    query_p = sub.add_parser("query")
    query_p.add_argument("query", nargs="+")
    sub.add_parser("cycle")
    sub.add_parser("latency")
    sub.add_parser("six")
    sub.add_parser("core")
    sub.add_parser("council")
    sub.add_parser("argon")
    sub.add_parser("decider")
    sub.add_parser("checks")
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    if args.command == "divisions":
        print(render_divisions())
    elif args.command == "merged":
        print(render_merged())
    elif args.command == "planned":
        print(render_planned())
    elif args.command == "lanes":
        for lane in LANES:
            print(f"{lane:<24} {LANE_TITLES[lane]:<42} {len(BY_LANE[lane])} divisions")
    elif args.command == "lane":
        name = args.name.lower()
        if name not in BY_LANE:
            print(f"Unknown lane {args.name!r}. Lanes: {', '.join(LANES)}")
            return 1
        print(render_lane(name))
    elif args.command == "division":
        print(render_division(args.query))
    elif args.command in ("route", "query"):
        found = route(" ".join(args.query))
        print(render_division(found["id"]) if found else "No division matched.")
        return 0 if found else 1
    elif args.command == "cycle":
        print(render_cycle())
    elif args.command == "latency":
        print(json.dumps(latency_self_test(), indent=2))
    elif args.command in ("six", "core"):
        print(render_six())
    elif args.command == "council":
        print(render_council())
    elif args.command in ("argon", "decider"):
        print(render_argon())
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
