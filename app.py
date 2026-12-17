from flask import Flask, render_template, request

from service import calculate_delivery

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            result, _ = calculate_delivery(
                float(request.form["weight"]),
                float(request.form["distance"]),
                request.form["kind"],
                "vip" in request.form,
            )
        except ValueError as exc:
            error = str(exc)

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
