from flask import Flask, render_template
import qrcode
import os

app = Flask(__name__)
os.makedirs("static/qr", exist_ok=True)

# Valeurs à remplacer par celles de tes tests
REPORT_HASH = "a1b2c3d4..."  # ton vrai hash
TX_HASH = "0x1234567890abcdef..."

# Génère QR code
qr = qrcode.make(f"https://verify.example.tn?hash={REPORT_HASH}")
qr.save("static/qr/report_qr.png")

@app.route("/")
def result():
    return render_template("result.html", tx_hash=TX_HASH, report_hash=REPORT_HASH)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)