import os
import json
import hashlib
from datetime import datetime
from flask import Flask, request, jsonify

# Import blockchain
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "building-defect-blockchain"))
from blockchain import save_to_blockchain

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('static/qr', exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    from flask import render_template
    return render_template('upload.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        file = request.files['file']
        location = request.form.get('location', 'Unknown')
        filename = file.filename
        file.save(os.path.join(UPLOAD_FOLDER, filename))

        # 🔥 Simulation IA
        import random
        is_crack = random.choice([True, False])
        confidence = round(random.uniform(0.85, 0.99), 3)

        return jsonify({
            "filename": filename,
            "location": location,
            "is_crack": is_crack,
            "confidence": confidence,
            "status": "Défaut détecté" if is_crack else "Aucun défaut"
        })
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/blockchain', methods=['POST'])
def save_to_blockchain_route():
    try:
        filename = request.form['filename']
        is_crack = request.form['is_crack'] in ['True', 'true', True]
        confidence = float(request.form['confidence'])
        location = request.form['location']

        # Générer le rapport JSON
        report = {
            "filename": filename,
            "status": "defect" if is_crack else "no_defect",
            "location": location,
            "detections": [{"class": "crack", "confidence": confidence}] if is_crack else [],
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }

        report_str = json.dumps(report, sort_keys=True)
        report_hash = hashlib.sha256(report_str.encode()).hexdigest()

        # Enregistrer sur blockchain
        tx_hash = save_to_blockchain(report_hash, location, report["status"])

        # Générer QR Code URL (simulation)
        qr_code_url = f"/static/qr/{report_hash}.png"  # à remplacer par ta génération réelle

        return jsonify({
            "tx_hash": tx_hash,
            "report_hash": report_hash,
            "qr_code_url": qr_code_url
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)
