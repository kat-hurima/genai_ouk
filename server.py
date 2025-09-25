from flask import Flask, request, jsonify, render_template
import subprocess
import json
import os

app = Flask(__name__)

# This route serves the HTML file to the browser
@app.route("/")
def index():
    return render_template("qa_bot.html")

@app.route("/ask", methods=["POST"])
def ask():
    # Get the question from the HTML request
    data = request.json
    question = data.get("question", "")

    # 'jac load' compiles the code; 'jac run' executes the walker
    result = subprocess.run(
        ["jac", "run", "qa_bot.jac", "ask_question", json.dumps({"question": question})],
        capture_output=True,
        text=True
    )
    
    # Check for errors in the subprocess execution
    if result.returncode != 0:
        return jsonify({"error": result.stderr}), 500

    # The output from the subprocess is a string, which we need to parse as JSON
    try:
        jaseci_output = json.loads(result.stdout)
        return jsonify(jaseci_output)
    except json.JSONDecodeError:
        return jsonify({"error": "Failed to parse Jaseci output."}), 500

if __name__ == "__main__":
    # The debug flag allows the server to auto-reload on code changes
    app.run(port=9000, debug=True)