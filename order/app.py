from flask import Flask
app = Flask(__name__)

@app.route("/")
def health_check():
    return "OK", 200

@app.route("/order")
def order():
    return {"status": "success", "service": "Order", "message": "Order #9876 placed successfully!"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)