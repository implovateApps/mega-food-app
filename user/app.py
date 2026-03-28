from flask import Flask
app = Flask(__name__)

@app.route("/")
def health_check():
    return "OK", 200

@app.route("/profile")
def profile():
    return {"status": "success", "service": "User Profile", "name": "Mehar", "role": "Premium Customer"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)