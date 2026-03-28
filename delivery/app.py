from flask import Flask
app = Flask(__name__)

@app.route("/")
def health_check():
    return "OK", 200

@app.route("/status")
def status():
    return {"status": "success", "service": "Delivery", "eta": "15 Mins", "location": "On the way!"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)