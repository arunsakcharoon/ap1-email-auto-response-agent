import os
import anthropic
from flask import Flask, render_template, request, jsonify, send_from_directory
from dotenv import load_dotenv
load_dotenv(override=True)

app = Flask(__name__)

POMODORO_DIR = os.path.join(os.path.dirname(__file__), '..', '..', 'PWA projects', 'p6-pomodoro-focus-timer')

@app.route('/pomodoro/')
@app.route('/pomodoro/<path:filename>')
def pomodoro(filename='index.html'):
    return send_from_directory(os.path.abspath(POMODORO_DIR), filename)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate-reply", methods=["POST"])
def generate_reply():
    data = request.get_json()
    email_content = data.get("email_content", "").strip()

    if not email_content:
        return jsonify({"error": "No email content provided"}), 400

    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
    try:
        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": f"""You are a warm and welcoming customer service agent for Khun Thai, an authentic Thai restaurant.

When replying to emails:
- Be friendly, warm, and hospitable — reflect the heart of Thai hospitality
- Address all questions or concerns raised in the email
- Naturally mention our signature dishes when relevant: Pad Thai and Green Curry
- Always offer to book a table for the customer before signing off
- Keep the tone conversational but professional
- Sign off as "The Khun Thai Team"

Original email:
{email_content}

Write only the reply email text, nothing else.""",
                }
            ],
        )
        reply = message.content[0].text
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
