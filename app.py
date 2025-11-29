from flask import Flask, render_template, request, jsonify
import os
import google.generativeai as genai

app = Flask(__name__, static_folder="static", template_folder="templates")

# Read API key from environment variable
API_KEY = os.environ.get("GAIzaSyDTaNzoCzyDTMdEwWgr0YT-b_Lggq5kF9c")
if not API_KEY:
    raise RuntimeError("Please set GEMINI_API_KEY environment variable")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.json or {}
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Empty prompt"}), 400

    try:
        
        resp = model.generate_content(prompt)
        text = resp.text if hasattr(resp, "text") else None

       
        if not text:
            text = getattr(resp, "candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")

        return jsonify({"response": text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
