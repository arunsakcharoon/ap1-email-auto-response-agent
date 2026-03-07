import os
import sys

# Make sure the root directory is on the path so templates/ can be found
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import anthropic
from flask import Flask, render_template, request, jsonify

# Point Flask to the templates folder at the project root
template_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "templates")
app = Flask(__name__, template_folder=template_dir)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate-reply", methods=["POST"])
def generate_reply():
    data = request.get_json()
    email_content = data.get("email_content", "").strip()

    if not email_content:
        return jsonify({"error": "No email content provided"}), 400

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return jsonify({"error": "ANTHROPIC_API_KEY environment variable is not set."}), 500

    client = anthropic.Anthropic(api_key=api_key)

    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": f"""You are an expert at writing professional yet friendly email replies.

Given the following email, write a well-crafted reply that is:
- Professional but warm in tone
- Clear and concise
- Addresses all points raised in the original email
- Ready to send (include greeting and sign-off)

Original email:
{email_content}

Write only the reply email text, nothing else.""",
                }
            ],
        )
        reply = message.content[0].text
        return jsonify({"reply": reply})
    except anthropic.AuthenticationError:
        return jsonify({"error": "Invalid API key. Check ANTHROPIC_API_KEY in Vercel environment variables."}), 401
    except anthropic.APIError as e:
        return jsonify({"error": f"Anthropic API error: {str(e)}"}), 502
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# DO NOT include app.run() — Vercel manages the server process itself
