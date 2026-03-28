from flask import Flask
app = Flask(__name__)

@app.route("/")
def health_check():
    return "OK", 200

@app.route("/pay")
def pay():
    return {"status": "success", "service": "Payment", "message": "$25 deducted securely via K8s Gateway."}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)