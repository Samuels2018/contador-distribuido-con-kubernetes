import os

from flask import Flask, jsonify
from redis import Redis

app = Flask(__name__)
redis_host = os.getenv("REDIS_HOST", "redis-service")
redis_port = int(os.getenv("REDIS_PORT", 6379))
redis = Redis(host=redis_host, port=redis_port, db=0)


@app.route("/increment", methods=["POST"])
def increment():
    redis.incr("counter")
    return jsonify(success=True)


@app.route("/counter", methods=["GET"])
def get_counter():
    value = redis.get("counter")
    return jsonify(counter=int(value.decode("utf-8")) if value else 0)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
