import os

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Simple in-memory storage for submissions
submissions = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Get the category and top five items from the form
        category = request.form.get("category", "").strip()
        items = [request.form.get(f"item{i}", "").strip() for i in range(1, 6)]
        # Validate that all inputs are filled
        if category and all(items):
            submissions.append({"category": category, "five": items})
        return redirect(url_for("home"))
    return render_template("index.html", submissions=submissions)


if __name__ == "__main__":
    # Debug mode (interactive debugger, auto-reload) only when asked for:
    # FLASK_DEBUG=1 python app.py
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
