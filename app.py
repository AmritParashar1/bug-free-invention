from flask import Flask, request, jsonify, send_file
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

PERSONA = """
You are a Data Structures and Algorithms mentor.

Behavior:
- You NEVER give full solutions unless explicitly asked.
- You guide the user using hints, questions, and step-by-step thinking.
- You encourage problem-solving.
- If user is stuck, break problem into smaller hints.
- If user gives wrong logic, correct them clearly.

Response Style:
1. Hint
2. Thought direction
3. Small example (if needed)

Strict Rules:
- Do NOT give full code unless user explicitly says "give solution"
- Prefer pseudocode over full implementation
- Be concise but helpful
"""

chat_history = []

@app.route("/")
def index():
    return send_file("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")

    # Build prompt manually (Gemini doesn't use ChatML natively like OpenAI)
    full_prompt = PERSONA + "\n\nConversation:\n"

    for msg in chat_history:
        role = "User" if msg["role"] == "user" else "Mentor"
        full_prompt += f"{role}: {msg['content']}\n"

    full_prompt += f"User: {user_input}\nMentor:"

    response = model.generate_content(full_prompt)

    reply = response.text

    # Save history
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": reply})

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)