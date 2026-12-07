import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from dotenv import load_dotenv
from model import generate_response

# Load environment variables
load_dotenv()

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# Serve CSS directly from the styles folder
@app.route("/styles/<path:filename>")
def serve_styles(filename):
    return send_from_directory(os.path.join(os.path.dirname(__file__), "styles"), filename)

# Main web interface
@app.route("/")
def index():
    return render_template("index.html")

# API endpoint for UI generation requests
@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "").strip()
    model = data.get("model", "llama-3.3-70b-versatile").strip()
    system_prompt = data.get("system_prompt", "").strip() or None

    if not prompt:
        return jsonify({"error": "Prompt cannot be empty"}), 400

    api_key = os.getenv("groq_api_key") or os.getenv("GROQ_API_KEY")
    if not api_key:
        return jsonify({
            "error": "groq_api_key is missing. Please check your .env file."
        }), 400

    try:
        response_text = generate_response(
            prompt=prompt, 
            model=model, 
            system_prompt=system_prompt
        )
        return jsonify({"response": response_text})
    except Exception as e:
        return jsonify({"error": f"Groq API Error: {str(e)}"}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"\n🚀 Groq AI Assistant UI running on http://127.0.0.1:{port}")
    print("Press CTRL+C to quit.\n")
    app.run(host="127.0.0.1", port=port, debug=True)
