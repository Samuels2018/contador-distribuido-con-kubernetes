import os

import requests
from flask import Flask, render_template

app = Flask(__name__)
backend_url = os.getenv("BACKEND_URL", "http://backend-service:5000")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/increment", methods=["POST"])
def increment():
    requests.post(f"{backend_url}/increment")
    return "", 204


@app.route("/counter")
def counter():
    response = requests.get(f"{backend_url}/counter")
    return response.json()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
