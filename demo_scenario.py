"""Przeprowadza syntetyczny komunikat przez reguły skanu bez dostępu do sieci."""
from datetime import datetime, timedelta
import json
from pathlib import Path

from community import SCENARIO_EVENT_PREFIX as EVENT_PREFIX
from event_lifecycle import reconcile
from osd_sources import normalize_pge

SCENARIO = Path(__file__).parent / "examples/demo/scenarios/planned.json"


def advance(previous, now, config, source_url):
    import app

    scenario = json.loads(SCENARIO.read_text(encoding="utf-8"))
    steps = scenario["steps"]
    position = previous.get("demo_scenario")
    if position and position["version"] != scenario["version"]:
        raise ValueError("Wersja zapisanego scenariusza wymaga migracji.")
    anchor = datetime.fromisoformat(position["cycle_started_at"]) if position else now
    index = position["step"] + 1 if position else 0
    if index == len(steps):
        if now < anchor + timedelta(seconds=scenario["cycle_seconds"]):
            return None
        anchor, index = now, 0
    step = steps[index]
    observed_at = anchor + timedelta(seconds=step["offset"])
    if observed_at > now:
        return None

    location = next((obj for obj in config["teryt_locations"] if obj["id"] == scenario["object_id"]), None)
    if location is None:
        raise ValueError("Brak obiektu demonstracyjnego w katalogu.")
    run = anchor.strftime("%Y%m%dt%H%M%S%f")
    identifier = EVENT_PREFIX + run
    event_key = f'pge:{identifier}:object:{location["id"]}'
    old = {key: event for key, event in previous["events"].items()
           if key.startswith("pge:" + EVENT_PREFIX)}
    missing = previous.get("demo_scenario_missing", {})
    matched = {}
    if "revoked" in step:
        start = anchor + timedelta(seconds=step["start_offset"])
        message = normalize_pge(dict(
            scenario["message"], uuid=identifier, revoked=step["revoked"],
            startAt=start.isoformat(), stopAt=(anchor + timedelta(minutes=12)).isoformat(),
            addresses=[{"teryt": {"citySym": location["city_sym"]}}],
            coordinates=[{"latitude": location["latitude"], "longitude": location["longitude"]}],
        ))
        message["source_url"] = source_url
        matched = app.normalize_source_events([message], config)
        if set(matched) != {event_key}:
            raise ValueError("Scenariusz nie dopasował dokładnie jednego obiektu.")
    complete = not step.get("incomplete", False)
    if complete:
        current, missing, departures = reconcile(old, matched, {identifier} if matched else set(), missing)
        history, _ = app.scan_history(old, current, departures, False, set(), observed_at.isoformat())
    else:
        current, history = old, []
    metadata = dict(
        version=scenario["version"], run_id=run, step=index, stage=step["name"],
        object_id=location["id"], event_id=event_key, cycle_started_at=anchor.isoformat(),
        simulated_at=observed_at.isoformat(), complete=complete,
        last_complete_at=observed_at.isoformat() if complete else position["last_complete_at"],
        cycle_seconds=scenario["cycle_seconds"], retention_days=scenario["retention_days"],
    )
    return current, missing, history, metadata
