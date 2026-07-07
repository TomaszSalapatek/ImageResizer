import re
from datetime import datetime

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello, User!</h1>"


@app.route("/hello/<name>")
def hello_there(name):
    now = datetime.now()
    formatted_now = now.strftime("%A, %d %B, %Y at %X")

    # Filter the name argument to letters only using regular expressions. URL arguments
    # can contain arbitrary text, so we restrict to safe characters only.
    match_object = re.match("[a-zA-Z]+", name)

    if match_object:
        clean_name = match_object.group(0)
    else:
        clean_name = "Friend"

    content = "Hello there, " + clean_name + "! It's " + formatted_now
    return content

@app.route("/about")
def show_about():
    content = "Here is powerfull web app which can resize image basing on megapixel. For space optimalization, but also for making images more artistic"
    return content

@app.route("/contact")
def show_contact():
    return """
<h2>Contact</h2>
<p>Email: placeholder@mail.com</p>
<p>Tel: +48 xxx-xxx-xxx</p>
"""

@app.route("/project")
def show_actual_version():
    return """
<h2>Pixel Resizer</h2>
<p>Version: 0.1</p>
<p>Features</p>
<p>Resize images</p>
<p>Choose amount of megapixels</p>
<p>Download results</p>
"""