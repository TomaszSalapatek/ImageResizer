from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def show_about():
    return render_template("about.html")


@app.route("/contact")
def show_contact():
    return render_template("contact.html") 


@app.route("/project")
def show_project():
    version = "0.1"
    author = "Tomasz"
    status = "Development"
    features = [
    "Resize images",
    "Choose amount of megapixels",
    "Download results"
    ]
    return render_template(
        "project.html",
        version=version,
        author=author,
        status=status,
        features = features
    )