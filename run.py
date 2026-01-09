from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Flask! Mera pehla Flask app"

@app.route("/about")
def about():
    return "Yeh About Page hai"

if __name__ == "__main__":
    app.run(debug=True)