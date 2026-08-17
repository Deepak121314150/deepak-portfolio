from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/resume")
def resume():
    return send_from_directory(
        "Deepak_Kumar_Resume",
        "Deepak_Kumar_Resume.pdf",
        as_attachment=False
    )

if __name__ == "__main__":
    app.run(debug=True)