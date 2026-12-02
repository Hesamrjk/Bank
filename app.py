from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Bank Backend is running"})

@app.route("/api/users")
def users():
    return jsonify({"users": []})

@app.route("/api/tasks")
def tasks():
    return jsonify({"tasks": []})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
  
