from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config["RESTFUL_JSON"] = {"ensure_ascii": False}

load_dotenv()
