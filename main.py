from flask import Flask, render_template, request, redirect

app = Flask(__name__)

users = []
posts = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        post = request.form["post"]
        posts.append(post)

        return redirect("/")

    return render_template("index.html", posts=posts)

@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]
    users.append(username)

    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):

    posts.pop(id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
