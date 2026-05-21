from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>John Portfolio</h1>
    <p>I build websites using Python.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)