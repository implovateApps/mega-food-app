from flask import Flask
app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>🍔 Welcome to MegaFood App</h1>
    <h3>Available Endpoints:</h3>
    <ul>
        <li><a href="/profile">/profile</a> - User Service</li>
        <li><a href="/restaurants">/restaurants</a> - Restaurant Service</li>
        <li><a href="/order">/order</a> - Order Service</li>
        <li><a href="/pay">/pay</a> - Payment Service</li>
        <li><a href="/status">/status</a> - Delivery Service</li>
        <li><a href="/notify">/notify</a> - Notification Service</li>
    </ul>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)