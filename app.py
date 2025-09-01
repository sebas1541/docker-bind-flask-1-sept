from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

@app.route('/students/', methods=['GET'])
def get_students():
    try:
        with open('students.json', encoding='utf-8') as file:
            students = json.load(file)
        return jsonify(students), 200
    except FileNotFoundError:
        return jsonify({"error": "students.json not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format"}), 500

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Flask Students API", "endpoints": ["/students/"]}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
