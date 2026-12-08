from flask import Flask, render_template, request

app = Flask(__name__)


# 1. Menampilkan file templates/index.html saat membuka http://127.0.0.1:5000/
@app.route("/")
def index():
    return render_template("index.html")


# 2. Memproses data saat tombol submit di index.html diklik
@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        nama = request.form["nm"]
        return f"Halo, {nama}! Login berhasil."
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)