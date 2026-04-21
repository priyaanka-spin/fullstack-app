from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/api")
def api():
    return jsonify({"message": "Once again Hello from backend 🚀"})

app.run(host="0.0.0.0", port=5000)
