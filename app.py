from flask import Flask, render_template, request, jsonify
from difflib import get_close_matches

app = Flask(__name__)

responses = {
    "hello": "Hello! Welcome. How can I help you?",
    "hi": "Hi! How can I help you today?",
    "services": "We provide online support and customer services.",
    "price": "Please tell me which product you want to know about.",
    "delivery": "Delivery usually takes 3 to 5 business days.",
    "contact": "You can contact our support team for assistance.",
    "hours": "Our business hours are 9 AM to 6 PM.",
    "thank you": "You're welcome! Have a great day."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json.get("message", "").lower().strip()

    if not message:
        return jsonify({"reply": "Please type a message."})

    match = get_close_matches(message, responses.keys(), n=1, cutoff=0.5)

    if match:
        reply = responses[match[0]]
    else:
        reply = "Sorry, I didn't understand. Please try asking about services, price, delivery or contact."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)