import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent / "production_log.json"

def log_production(trace_id, image_path, radar, invariants, judgement, routing):
    log = {
        "timestamp": datetime.utcnow().isoformat(),
        "trace_id": trace_id,
        "image": image_path,
        "radar": radar,
        "invariants": invariants,
        "judgement": judgement,
        "routing": routing
    }

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2)
