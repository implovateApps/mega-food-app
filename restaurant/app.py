from flask import Flask
app = Flask(__name__)

@app.route("/")
def health_check():
    return "OK", 200

@app.route("/restaurants")
def restaurants():
    return {"status": "success", "service": "Restaurant", "list": ["Pizza Hub", "Burger Point", "Sushi World"]}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)