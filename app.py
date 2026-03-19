from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

chat_history = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("question")
    chat_history.append({"role": "user", "content": user_input})

    try:
        chat_completion = client.chat.completions.create(
            messages=chat_history,
            model="llama-3.3-70b-versatile", 
        )
        answer = chat_completion.choices[0].message.content
        chat_history.append({"role": "assistant", "content": answer})
        
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": "Error: " + str(e)})

if __name__ == "_main_":
    app.run(debug=True)