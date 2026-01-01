# report_generator.py
import json
import hashlib
from datetime import datetime
import os

REPORTS_DIR = "output/reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def generate_report(detections, user_input=None):
    """
    Génère un rapport JSON et son hash SHA-256.
    
    Args:
        detections (list): Liste de défauts (ex: [{"class": "crack", "confidence": 0.95}])
        user_input (dict): Contient "location", etc.
        
    Returns:
        tuple: (report_dict, report_hash, report_path)
    """
    inspection_id = f"INS-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}"
    location = user_input.get("location", "Unknown") if user_input else "Unknown"
    
    report = {
        "inspection_id": inspection_id,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "status": "defect" if detections else "no_defect",
        "location": location,
        "detections": detections,
        "validated_by": user_input.get("user_id", "system") if user_input else "system"
    }
    
    # Générer le hash
    report_str = json.dumps(report, sort_keys=True, ensure_ascii=False)
    report_hash = hashlib.sha256(report_str.encode()).hexdigest()
    
    # Sauvegarder le rapport
    report_path = os.path.join(REPORTS_DIR, f"{inspection_id}.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    return report, report_hash, report_path