from flask import Flask, render_template, request
from data import nama, about_me, education, experience, skill, tanya_jawab

app = Flask(__name__)

@app.route("/")
def home():
        return render_template("index.html", 
        nama=nama, about_me=about_me, 
        education=education, experience=experience, 
        skill=skill,)

@app.route("/tentang")
def tentang():
    return render_template("tentang.html")

@app.route("/tanya", methods=["POST"])
def tanya():
    topik = request.form["topik"]
    jawaban = tanya_jawab.get(topik, "Topik tidak ditemukan.")
    return render_template("index.html", about_me=about_me, nama=nama, tentang=tentang, 
                               education=education, skill=skill, 
                               experience=experience, jawaban=jawaban)
if __name__ == "__main__":
    app.run(debug=True)