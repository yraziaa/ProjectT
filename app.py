from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route("/")
def main():
    return redirect(url_for("login"))

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/login/daftar")
def daftar():  
    return render_template("daftar.html")

@app.route("/home")
def home():
    return render_template("index.html")

@app.route("/home/tentang")
def tentang():
    return render_template("tentang.html")

if __name__ == "__main__":
    app.run(debug=True)
