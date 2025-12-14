import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path(__file__).parent / "production_log.json"

def log_production(
    trace_id,
    image_path,
    radar,
    invariants,
    judgement,
    routing
):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "trace_id": trace_id,
        "image_path": image_path,
        "radar": radar,
        "invariants": invariants,
        "judgement": judgement,
        "routing": routing
    }

    if LOG_FILE.exists():
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            logs = json.load(f)
    else:
        logs = []

    logs.append(log_entry)

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2, ensure_ascii=False)
