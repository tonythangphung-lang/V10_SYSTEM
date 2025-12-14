import json
from datetime import datetime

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

    print("PRODUCTION_LOG:")
    print(json.dumps(log, indent=2))
