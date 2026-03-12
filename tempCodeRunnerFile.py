from flask import Flask, render_template, request
import requests
from crop_logic import smart_crop_recommend

app = Flask(__name__)
API_KEY = "YOUR_OPENWEATHER_API_KEY"  # <-- yahan apna key dalna

@app.route("/", methods=["GET","POST"])
def home():
    advice = None
    weather_data = None

    if request.method == "POST":
        city = request.form["city"]
        soil = request.form["soil"]

        # Fetch weather
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()

        temp = res["main"]["temp"]
        humidity = res["main"]["humidity"]

        advice = smart_crop_recommend(temp, soil)
        weather_data = (temp, humidity)

    return render_template("index.html", advice=advice, weather=weather_data)

if __name__ == "__main__":
    app.run(debug=True)