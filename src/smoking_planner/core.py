"""Smoking and Barbecue Planner core: hours, stall, wood, rub."""

import math

MEATS = {
    # hours per kg at 110 C, target internal C, stall-prone
    "brisket": (2.2, 96, True),
    "pork_shoulder": (1.8, 95, True),
    "ribs": (1.1, 92, True),
    "chicken": (0.8, 74, False),
    "salmon": (0.5, 63, False),
}
WOODS = {"oak", "hickory", "mesquite", "apple", "cherry", "pecan", "alder"}


def demo_request():
    return {"meat": "pork_shoulder", "weight_kg": 3.4, "smoker_temp_c": 115,
            "wood": "oak", "rub_salt_pct": 0.9, "wrap": True}


def plan_smoke(req):
    meat = req.get("meat")
    if meat not in MEATS:
        raise ValueError("meat must be one of " + "|".join(sorted(MEATS)))
    weight = float(req["weight_kg"])
    temp = float(req["smoker_temp_c"])
    wood = req.get("wood", "oak")
    if wood not in WOODS:
        raise ValueError("wood must be one of " + "|".join(sorted(WOODS)))
    salt_pct = float(req.get("rub_salt_pct", 0.9))
    wrap = bool(req.get("wrap", False))
    if not 0 < weight <= 15:
        raise ValueError("weight_kg must be 0-15")
    if not 70 <= temp <= 200:
        raise ValueError("smoker_temp_c must be 70-200")
    if not 0 <= salt_pct <= 3:
        raise ValueError("rub_salt_pct must be 0-3")
    h_per_kg, target, stall_prone = MEATS[meat]
    hours = h_per_kg * weight * (110.0 / temp) ** 1.5
    if wrap and stall_prone:
        hours *= 0.85
    hours = max(0.5, hours)
    wood_chunks = max(1, math.ceil(hours * 0.8))
    rub_g = weight * 22
    salt_g = weight * 1000 * salt_pct / 100
    stall_start = hours * 0.42
    stall_end = hours * 0.62
    spritzes = max(0, int((hours - 2) / 0.75)) if hours > 2 else 0
    rows = [
        {"label": "Fire and wood", "value": "%s · %d chunks" % (wood, wood_chunks),
         "note": "Clean, thin blue smoke; thick white smoke turns bitter."},
        {"label": "Rub", "value": "%.0f g rub · %.0f g salt" % (rub_g, salt_g),
         "note": "Salt at %.1f%% of meat weight; rest rubbed overnight if you can." % salt_pct},
        {"label": "Set the bark", "value": "first 2 h untouched",
         "note": "No peeking: bark needs dry heat before any spritz."},
    ]
    if stall_prone:
        rows.append({"label": "The stall (65-75 °C)",
                     "value": "expect h %.1f-%.1f" % (stall_start, stall_end),
                     "note": "Evaporative cooling parks the temperature. Patience, or wrap."})
        rows.append({"label": "Wrap decision",
                     "value": "wrap in paper/foil" if wrap else "ride it out unwrapped",
                     "note": "Wrapping saves ~15% time and softens bark; paper keeps more crust."})
    if spritzes:
        rows.append({"label": "Spritz", "value": "every 45 min · ~%d times" % spritzes,
                     "note": "Water or diluted apple juice, only after the bark sets."})
    rows.append({"label": "Done", "value": "%d °C internal + probe-tender" % target,
                 "note": "Cook to tenderness, not to the clock. Rest wrapped 30-60 min."})
    rows.append({"label": "Food safety", "value": "avoid 4-60 °C zone",
                 "note": "Verify with a probe thermometer; chill leftovers fast."})
    return {
        "headline": "%s %.1f kg at %.0f °C — about %.1f h, target %d °C"
                    % (meat.replace("_", " "), weight, temp, hours, target),
        "hero_pct": min(100.0, hours / 14 * 100),
        "hero_label": "%.1f h low-and-slow · %s smoke · %s"
                      % (hours, wood, "wrapped" if wrap and stall_prone else "unwrapped"),
        "kpi_values": ["%.1f h" % hours, str(wood_chunks), "%.0f g" % rub_g, "%d °C" % target],
        "rows": rows,
        "chart": [
            {"label": "time score", "value": min(100.0, hours / 14 * 100)},
            {"label": "smoker heat %", "value": min(100.0, temp / 200 * 100)},
            {"label": "weight score", "value": min(100.0, weight / 8 * 100)},
            {"label": "wood score", "value": min(100.0, wood_chunks * 9)},
        ],
        "hours": hours,
        "wood_chunks": wood_chunks,
        "rub_g": rub_g,
        "salt_g": salt_g,
        "target_temp_c": target,
        "stall_window_h": [round(stall_start, 1), round(stall_end, 1)] if stall_prone else None,
    }
