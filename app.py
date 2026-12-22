import json
import os
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api")
def api():
    return jsonify(json.loads(Path(__file__).with_name("data.json").read_text()))
