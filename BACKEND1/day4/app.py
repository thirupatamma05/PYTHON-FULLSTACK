from flask import Flask, request

app = Flask(__name__)

@app.route("/checking", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def home():
    if request.method == "GET":
        return "this is get request"
    elif request.method == "POST":
        return "this is post request"
    elif request.method == "PUT":
        return "this is put request"
    elif request.method == "DELETE":
        return "this is delete req"
    elif request.method == "PATCH":
        return "this is patch req"
    else:
        return "bad request"

if __name__ == "__main__":
    app.run(debug=True)