
from graph import graph_workflow
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        weight_kg = float(request.form['weight_kg'])

        height_m = float(request.form['height_m'])

        initial_state = {
            "weight_kg": weight_kg,
            "height_m": height_m
        }

        final_state = graph_workflow(initial_state)

        return render_template(
            "index.html",
            final_state=final_state
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
