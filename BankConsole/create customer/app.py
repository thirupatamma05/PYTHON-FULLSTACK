from flask import Flask, request, redirect, render_template

app = Flask(__name__)

@app.route("/dashboard")
def home():
    return render_template("index.html")

@app.route("/createCustomer", methods=["POST"])
def createCustomer():
    cacc = request.form["cacc"]
    cname = request.form["cname"]
    cmobile = request.form["cmobile"]
    cemail = request.form["cemail"]
    cbalance = request.form["cbalance"]
    
    # Auto password: first 3 of name + @ + first 3 of mobile
    cpassword = cname[:3] + "@" + cmobile[:3]
    
    print("data came: ")
    print(cacc, cname, cmobile, cemail, cbalance, cpassword)
    
    return "data inserted"

if __name__ == "__main__":
    app.run(debug=True)