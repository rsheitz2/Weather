import os
from dotenv import load_dotenv
import requests
from flask import Flask, render_template, request

# load .env file into the environment (development convenience)
load_dotenv()

app = Flask(__name__)

class WeatherError(Exception):
    pass


def get_weather(city: str, units: str = "metric") -> dict:
    """Query OpenWeatherMap for current weather in *city*.

    ``units`` may be ``"metric"`` (Celsius) or ``"imperial"``
    (Fahrenheit); metric is the default. Returns a dict containing
    ``temp`` (in the requested units) and ``icon`` code. Raises
    ``WeatherError`` on failure.
    """
    # read key after dotenv has populated os.environ
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        raise WeatherError("OPENWEATHER_API_KEY environment variable not set")

    if units not in ("metric", "imperial"):
        raise WeatherError(f"invalid units {units!r}")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": units}
    resp = requests.get(url, params=params, timeout=5)
    if resp.status_code != 200:
        raise WeatherError(f"API request failed: {resp.status_code} {resp.text}")
    data = resp.json()

    try:
        temp = data["main"]["temp"]
        icon = data["weather"][0]["icon"]
    except (KeyError, IndexError) as e:
        raise WeatherError("unexpected response structure")

    return {"temp": temp, "icon": icon}


@app.route("/", methods=["GET"])
def index_get():
    return render_template("index.html")


@app.route("/", methods=["POST"])
def index_post():
    city = request.form.get("city", "").strip()
    if not city:
        return render_template("index.html", error="Please enter a city name")

    # determine desired units; default to metric (Celsius)
    units = request.form.get("units", "metric")
    if units not in ("metric", "imperial"):
        units = "metric"

    try:
        weather = get_weather(city, units=units)
    except WeatherError as e:
        return render_template("index.html", error=str(e))

    return render_template(
        "index.html",
        weather=weather,
        city=city,
        units=units,
    )


if __name__ == "__main__":
    app.run(debug=True)
