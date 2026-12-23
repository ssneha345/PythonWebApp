from flask import Flask, request, jsonify 

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to python flask application"

@app.route("/hello", methods =["GET"])
def hello():
    name = request.args.get("name","Guest")

    return jsonify(
        {
            "message":f"Hello {name}",
            "framework": "Flask"
        }
    )

@app.route("/tasks", methods =["GET"])
def get_tasks():
    tasks =[
        {
            "id":1234,
            "topic":"first topic",
            "assigned to ": "sneha"
        },
         {
            "id":1235,
            "topic":"second topic",
            "assigned to ": "sneha sharma"
        }
    ]

    return jsonify(tasks),200

    if __name__ == "__main__":
        app.run(debug=True)