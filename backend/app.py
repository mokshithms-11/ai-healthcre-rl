import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from flask_cors import CORS
from routes.patient_routes import patient_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(patient_bp)

@app.route("/")
def home():
    return {"status": "AI Healthcare RL API Running", "version": "2.0"}

if __name__ == "__main__":
    app.run(debug=True, port=5001)