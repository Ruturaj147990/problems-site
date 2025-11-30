from flask import Flask, render_template, abort

from problems_data import PROBLEMS

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", problems=PROBLEMS)


@app.route("/problems/<int:problem_id>")
def problem_detail(problem_id):
    problem = next((p for p in PROBLEMS if p["id"] == problem_id), None)
    if problem is None:
        abort(404)
    return render_template("problem_detail.html", problem=problem)


if __name__ == "__main__":
    app.run(debug=True)
