from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        try:
            N = float(request.form["N"])
            P = float(request.form["P"])
            K = float(request.form["K"])
            temperature = float(request.form["temperature"])
            humidity = float(request.form["humidity"])
            ph = float(request.form["ph"])
            rainfall = float(request.form["rainfall"])

            # Simple logic (demo)
            if rainfall > 100:
                result = "Rice"
            else:
                result = "Wheat"

            return f"Recommended Crop: {result}"

        except:
            return "Please fill all details correctly"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)