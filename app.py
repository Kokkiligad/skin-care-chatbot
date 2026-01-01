from flask import Flask, render_template, request, jsonify
from src.chatbot import analyze_input

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No input provided"}), 400

    user_text = data["text"]
    result = analyze_input(user_text)

    return jsonify({
        "message": f"Predicted benefit: {result['effect']}",
        "guidance": result["guidance"]
    })

if __name__ == "__main__":
    app.run(debug=True)
