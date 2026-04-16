from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

app = Flask(__name__)
CORS(app)

data_store = []

# simple ML load (optional)
try:
    model = pickle.load(open("backend/model.pkl", "rb"))
except:
    model = None

def rule_check(domain):
    suspicious_words = ["g00gle", "faceb00k", "amaz0n", "paypa1", "whats0pp"]
    for word in suspicious_words:
        if word in domain:
            return 1
    return 0

@app.route("/alert", methods=["POST"])
def alert():
    data = request.json
    domain = data.get("domain", "")

    # features
    features = [len(domain), domain.count('.'), int(any(c.isdigit() for c in domain))]

    ml_result = 0
    if model:
        ml_result = model.predict([features])[0]

    rule_result = rule_check(domain)

    final = max(ml_result, rule_result)

    status = "SUSPICIOUS" if final == 1 else "SAFE"

    result = {
        "domain": domain,
        "status": status
    }

    data_store.insert(0, result)  # latest on top

    return jsonify(result)


@app.route("/data")
def get_data():
    return jsonify(data_store)


if __name__ == "__main__":
    print("🚀 Server running on http://127.0.0.1:8000")
    app.run(port=8000)