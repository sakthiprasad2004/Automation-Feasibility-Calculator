from flask import Flask, request, jsonify
from flask_cors import CORS
import csv
from flask import send_file
import sqlite3
from calculator import calculate_feasibility

app = Flask(__name__)
CORS(app)

DB_NAME = "database.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_name TEXT,
            manual_time INTEGER,
            frequency INTEGER,
            error_rate REAL,
            complexity INTEGER,
            maintenance_effort REAL,
            roi REAL,
            risk_score REAL,
            recommendation TEXT
        )
    """)
    conn.commit()
    conn.close()

create_table()

@app.route("/evaluate", methods=["POST"])
def evaluate():
    data = request.json
    result = calculate_feasibility(data)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO evaluations (
            process_name, manual_time, frequency,
            error_rate, complexity, maintenance_effort,
            roi, risk_score, recommendation
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data['process_name'],
        data['manual_time'],
        data['frequency'],
        data['error_rate'],
        data['complexity'],
        data['maintenance_effort'],
        result['roi'],
        result['risk_score'],
        result['recommendation']
    ))
    conn.commit()
    conn.close()

    return jsonify(result)

@app.route("/export", methods=["GET"])
def export_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM evaluations")
    rows = cursor.fetchall()
    conn.close()

    file_name = "automation_results.csv"

    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "ID", "Process Name", "Manual Time", "Frequency",
            "Error Rate", "Complexity", "Maintenance Effort",
            "ROI", "Risk Score", "Recommendation"
        ])
        writer.writerows(rows)

    return send_file(file_name, as_attachment=True)

@app.route("/history", methods=["GET"])
def history():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT process_name, roi, risk_score, recommendation 
        FROM evaluations ORDER BY id DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    history_data = []
    for row in rows:
        history_data.append({
            "process": row[0],
            "roi": row[1],
            "risk": row[2],
            "recommendation": row[3]
        })

    return jsonify(history_data)

if __name__ == "__main__":
    app.run(debug=True)
