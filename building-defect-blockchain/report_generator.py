import json
import hashlib
from datetime import datetime
import os

def generate_report(defects, user_input):
    report = {
        "inspection_id": f"INS-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "status": "defect" if defects else "no_defect",
        "location": user_input.get("location", "Unknown"),
        "detections": defects,
        "validated_by": "system"
    }
    report_str = json.dumps(report, sort_keys=True)
    report_hash = hashlib.sha256(report_str.encode()).hexdigest()
    
    os.makedirs("output/reports", exist_ok=True)
    with open(f"output/reports/{report['inspection_id']}.json", "w") as f:
        json.dump(report, f, indent=2)
    
    return report, report_hash, None