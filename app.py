from flask import Flask, render_template, request
from weather_utils import fetch_weather
from weather_module import Weather

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    weather_results = []
    errors = []

    if request.method == "POST":

        cities_input = request.form.get("cities", "").strip()

        if not cities_input:
            errors.append("Please enter at least one city name.")
        else:

            city_names = [c.strip() for c in cities_input.split(",") if c.strip()]

            if not city_names:
                errors.append("No valid city names found.")
            else:

                for city in city_names:
                    try:
                        weather = fetch_weather(city)
                        weather_results.append(weather)
                    except Exception as e:
                        errors.append(f"Could not fetch weather for '{city}': {e}")


    return render_template("index.html", weather_results=weather_results, errors=errors)


if __name__ == "__main__":
    app.run(debug=True)
