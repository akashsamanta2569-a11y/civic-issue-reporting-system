from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# temporary storage (later we will use MongoDB)
reports = []

@app.route("/")
def home():
    return jsonify({"message": "Civic Issue Reporting API Running"})

# API to submit report
@app.route("/api/report", methods=["POST"])
def create_report():
    data = request.json

    report = {
        "title": data.get("title"),
        "description": data.get("description"),
        "location": data.get("location")
    }

    reports.append(report)

    return jsonify({
        "message": "Report submitted successfully",
        "report": report
    })

# API to get all reports
@app.route("/api/reports", methods=["GET"])
def get_reports():
    return jsonify(reports)

if __name__ == "__main__":
    app.run(debug=True)