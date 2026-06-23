from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

from services.assistant_service import AssistantService

load_dotenv()

app = Flask(__name__)
assistant_service = AssistantService()


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/ask")
def ask():
    data = request.get_json(silent=True) or request.form
    question = (data.get("question") or "").strip()

    if not question:
        return jsonify({"error": "Informe uma pergunta."}), 400

    result = assistant_service.answer(question)
    return jsonify(result)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)
