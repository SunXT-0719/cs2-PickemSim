"""December 1 pre-event forecast for the confirmed Singapore Stage 3 field."""

import json
import math
from pathlib import Path

from win_probability import bo3_map_probability, bo3_win_probability


def load_stage3_forecast(pool, form_weight=0.5, use_opening_prices=True):
    """Return the dated ratings and BO3 probabilities in both matchup directions."""
    snapshot_path = Path(__file__).with_name("data") / "stage3_2026-12-01.json"
    with snapshot_path.open(encoding="utf-8") as source:
        data = json.load(source)
    seeds = sorted(pool, key=lambda code: pool[code]["seed"])
    if seeds != data["seeds"]:
        raise ValueError("The December 1 forecast requires the confirmed Stage 3 seed order")
    if not 0 <= form_weight <= 1:
        raise ValueError("The form weight must be between zero and one")

    teams = data["teams"]
    latest = {c: dict(teams[c]["latest"], name=pool[c]["name"], code=c, seed=pool[c]["seed"])
              for c in seeds}
    probabilities = {}
    for a in seeds:
        for b in seeds:
            if a == b:
                continue
            p = bo3_map_probability(teams[a]["prior"], teams[b]["prior"])
            # A finite form adjustment leaves probability zero or one unchanged.
            if 0 < p < 1:
                log_odds = math.log(p / (1 - p)) + teams[a]["form"] - teams[b]["form"]
                p = 1 / (1 + math.exp(-log_odds))
            current_series = bo3_win_probability(latest[a], latest[b])
            probabilities[a, b, True] = ((1 - form_weight) * current_series
                                         + form_weight * (3 - 2 * p) * p * p)

    if use_opening_prices:
        for quote in data["opening_series_odds"]:
            a, b = quote["a"], quote["b"]
            if abs(latest[a]["seed"] - latest[b]["seed"]) != 8:
                raise ValueError(f"Opening price is for a different matchup: {a} vs {b}")
            p = quote["odds_b"] / (quote["odds_a"] + quote["odds_b"])
            probabilities[a, b, True, "opening"] = p
            probabilities[b, a, True, "opening"] = 1 - p
    return latest, probabilities
