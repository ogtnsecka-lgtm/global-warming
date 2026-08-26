import flask, requests
from flask import Flask
import codecs

app = Flask(__name__)

@app.route("/")
def main_page():
    with open("templates/index.html",encoding="UTF-8") as f:
        code = f.read()
    return code
app.run(debug=True)