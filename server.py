from flask import Flask, request, jsonify 
from flask_cors import CORS
import asyncio

from chatbot import Chatbot

app = Flask(__name__)
CORS(app)
chatbot = Chatbot()

rem = {
	"total conv":0,
	"chat_data":""
}
@app.route("/",methods=["GET"])
def ans():
	return jsonify({"homepage":"this is backend of chatbot"})
	
@app.route("/message", methods=["POST"])
def message():
	print("Received a message request")
	data = request.get_json(silent=True) or {}
	print(data)
	user_message = data.get("message")
	if not user_message:
		return jsonify({"error": "No message provided"}), 400
	try:
		if rem["total conv"]<10:
			rem["chat_data"]+=f"User: {user_message}\n"
			rem["total conv"]+=1
			reply = asyncio.run(chatbot.get_response(user_message,rem["chat_data"]))
			print(reply)
			rem["chat_data"]+=f"Bot: {reply}\n"
		else :
			rem["total conv"]=0
			rem["chat_data"]=""
			reply = "Conversation limit reached. Starting a new conversation."
	except Exception as e:
		return jsonify({"error": str(e)}), 500
	return jsonify({"reply": reply})


if __name__ == "__main__":
	app.run(debug=True, host="0.0.0.0", port=5000)


