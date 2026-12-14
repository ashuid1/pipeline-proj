from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h2>Hello! My First Jenkins Freestyle CI/CD Project-2</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
