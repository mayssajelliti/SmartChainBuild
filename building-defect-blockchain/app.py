# app.py
import sys
import os

import json
import hashlib
from datetime import datetime
from flask import Flask, request, render_template, redirect, url_for
from detector import detect_crack


import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "building-defect-blockchain"))
from blockchain import save_to_blockchain 
app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('static/qr', exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('upload.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return "Aucun fichier", 400
    
    file = request.files['file']
    if file.filename == '':
        return "Nom vide", 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # IA
    result = detect_crack(filepath)

    # Rediriger vers result.html avec les paramètres
    return redirect(url_for('show_result',
        filename=file.filename,
        is_crack=result["is_crack"],
        confidence=result["confidence"]
    ))

@app.route('/result')
def show_result():
    return render_template('result.html')

@app.route('/blockchain', methods=['POST'])
def save_to_blockchain_route():
    filename = request.form['filename']
    is_crack = request.form['is_crack'] == 'True'
    confidence = float(request.form['confidence'])
    location = request.form['location']
    
    # 🔥 Générer le rapport JSON directement (pas de report_generator.py)
    report = {
        "filename": filename,
        "status": "defect" if is_crack else "no_defect",
        "location": location,
        "detections": [{"class": "crack", "confidence": confidence}] if is_crack else [],
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

    # 🔥 Calculer le hash SHA-256
    report_str = json.dumps(report, sort_keys=True)
    report_hash = hashlib.sha256(report_str.encode()).hexdigest()

    # 🔥 Enregistrer sur la blockchain
    tx_hash = save_to_blockchain(report_hash, location, report["status"])

   

    return f"""
    <h2>✅ Enregistré sur la Blockchain</h2>
    <p><strong>TxHash :</strong> {tx_hash}</p>
    <p><strong>Rapport Hash :</strong> {report_hash}</p>
   
    <p><a href="/">Nouvelle inspection</a></p>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)