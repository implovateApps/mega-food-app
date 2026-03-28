from flask import Flask
app = Flask(__name__)

@app.route("/")
def health_check():
    return "OK", 200

@app.route("/notify")
def notify():
    return {"status": "success", "service": "Notification", "message": "SMS and Email sent to customer."}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)