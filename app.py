from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def hello_world():
	return jsonify({
	"message": "Ministry of Jokes is now open!",
	"version": 0.1
	})
