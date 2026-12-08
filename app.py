from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        nama = request.form["nm"]
        return f"Halo, {nama}! Login berhasil."
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)