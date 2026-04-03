from flask import Flask, render_template, request, jsonify
from agents import agent_a, agent_b

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    user_symptom = data.get("symptom")
    
    # Agent A generates follow-up question
    followup = agent_a(user_symptom)
    
    return jsonify({"followup": followup})

@app.route("/respond", methods=["POST"])
def respond():
    data = request.json
    user_symptom = data.get("symptom")
    followup_question = data.get("followup")
    user_answer = data.get("answer")
    
    # Agent B generates final response
    final_response = agent_b(user_symptom, followup_question, user_answer)
    
    return jsonify({"response": final_response})

if __name__ == "__main__":
    app.run(debug=True)
