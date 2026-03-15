from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-pro")

# Home route
@app.route("/")
def home():
    return "Career Guidance Chatbot is Running!"

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"].lower()

    if user_input == "hello":
        return jsonify({"reply": "Hello! What can I help you today?"})

    elif "career" in user_input:
        return jsonify({"reply": "You can become Software Developer, Data Scientist, or AI Engineer."})

    elif "skills" in user_input:
        return jsonify({"reply": "Important skills are Python, Machine Learning, and Problem Solving."})

    elif "course" in user_input:
        return jsonify({"reply": "You can study courses like AI, Data Science, or Web Development."})

    else:
        return jsonify({"reply": "Invalid prompt. Ask only career related questions."})

if __name__ == "__main__":
    app.run(debug=True)