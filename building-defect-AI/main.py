# app.py
from flask import Flask, request, render_template, jsonify
from detector import detect_crack
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('upload.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "Aucun fichier"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Nom vide"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # Appel au détecteur → retourne {"is_crack": bool, "confidence": float, ...}
    result = detect_crack(filepath)

    status_text = "Défaut détecté" if result["is_crack"] else "Aucun défaut"

    return jsonify({
        "filename": file.filename,
        "is_crack": result["is_crack"],
        "status": status_text,
        "confidence": result["confidence"]
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)