import json
import os
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)

@app.get("/api/health")
def health():
    return jsonify(status="ok", service="flask-backend", version="webhook-v1")

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api")
def api():
    return jsonify(json.loads(Path(__file__).with_name("data.json").read_text()))

client = MongoClient(os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017"), serverSelectionTimeoutMS=3000)
collection = client[os.environ.get("MONGO_DB", "git_assignment")].todos

@app.post("/submittodoitem")
def submit_todo():
    data = request.get_json(silent=True) if request.is_json else request.form
    if not isinstance(data, dict) and not hasattr(data, "get"):
        return jsonify(error="Expected an object or form"), 400
    item = {}
    for key, limit in (("itemName", 200), ("itemDescription", 5000)):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            return jsonify(error=f"{key} must be a nonempty string up to {limit} characters"), 400
        item[key] = value.strip()
    for key in ("itemId", "itemUuid", "itemHash"):
        value = data.get(key)
        if value:
            if not isinstance(value, str) or len(value) > 200:
                return jsonify(error=f"Invalid {key}"), 400
            item[key] = value
    try:
        result = collection.insert_one(item)
    except PyMongoError:
        return jsonify(error="Database unavailable"), 503
    return jsonify(message="Item saved", id=str(result.inserted_id)), 201

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
