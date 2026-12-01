from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    visitor_ip = request.headers.get(
        "CF-Connecting-IP",
        request.remote_addr
    )

    timestamp = datetime.now().astimezone()

    print("Visitor IP:", visitor_ip)
    print("Time:", timestamp)
    print("------------------------")

    return """
    <h1>Rajveer's Android Security Lab</h1>
    <p>This is an authorized testing page.</p>
    <p>Your visit's network IP is being recorded
    for this demonstration.</p>
    """

app.run(host="127.0.0.1", port=5000)
