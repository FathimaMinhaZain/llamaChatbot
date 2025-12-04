from flask import Flask, render_template, request, jsonify
from main import chat_response

app = Flask(__name__)   

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.get_json() or {}
    question = data.get("question", "")
    context = data.get("context", "")
    reply = chat_response(question, context)
    new_context = context + f"\nUser: {question}\nBot: {reply}"
    return jsonify({"reply": reply, "context": new_context})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)