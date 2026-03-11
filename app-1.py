from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # Netlify frontend se request aayegi isliye CORS zaroori hai

GROQ_API_KEY = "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"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

@app.route('/')
def home():
    return "StudyPK Backend Online ✓"

@app.route('/ai', methods=['POST'])
def ai():
    try:
        data = request.get_json(force=True, silent=True)
        if not data:
            return jsonify({"error": "JSON data nahi mila"}), 400

        prompt = data.get('prompt', '').strip()
        if not prompt:
            return jsonify({"error": "Prompt empty hai"}), 400

        headers = {
            "Authorization": "Bearer " + GROQ_API_KEY,
            "Content-Type": "application/json"
        }

        body = {
            "model": "llama-3.1-8b-instant",
            "messages": [
                {
                    "role": "system",
                    "content": "You are StudyBot, a helpful AI study assistant for Pakistani students (11th/12th class Punjab Board Pakistan). Answer clearly, use **bold** for key terms. Mix Urdu and English naturally. Be encouraging and concise."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 1024,
            "temperature": 0.5
        }

        response = requests.post(GROQ_URL, json=body, headers=headers, timeout=30)
        result = response.json()

        if "error" in result:
            return jsonify({"error": result["error"].get("message", "Groq error")}), 500

        answer = result["choices"][0]["message"]["content"]
        return jsonify({"answer": answer})

    except requests.exceptions.Timeout:
        return jsonify({"error": "Timeout — internet check karo"}), 500
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Connection error"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
