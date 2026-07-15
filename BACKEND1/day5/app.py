from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    c = [(1,"srilakshmi","cse",(2,"bhargavi","cit"),(3,"saisree","b.pharm"),(4,"jayasree","dp"))]
    return render_template('index.html', colors = c)

if __name__ == '__main__':
    app.run(debug=True)