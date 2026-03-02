# Weather Flask App

This repository contains a simple Flask application that allows users to enter a city
name and retrieve the current weather along with an icon showing the conditions.

The application is structured under the `Weather/` directory and is meant to be
run locally for demonstration or educational purposes.

---

## Project structure

```
/                          # workspace root
├── README.md              # this file
└── Weather/
    ├── app.py             # Flask application source
    ├── __init__.py        # exports app for tests
    ├── requirements.txt   # list of dependencies
    ├── templates/
    │   └── index.html     # Jinja2 template for the UI
    └── tests/
        └── test_app.py    # pytest tests using Flask test client
```

## Prerequisites

* Python 3.8+ (venv recommended)
* `pip` for installing dependencies
* A free API key from [OpenWeatherMap](https://openweathermap.org/). See below.

## Getting an API key

1. Register at https://openweathermap.org/ (free tier available).
2. Visit your account dashboard and create a new API key under "API keys".
3. Copy the key for use in step 2 below.

## Setup

```bash
cd /home/robrunner/Documents/Projects/Tests/Weather
python -m venv venv            # optional but recommended
source venv/bin/activate       # activate virtualenv
pip install -r requirements.txt

# export your OpenWeatherMap key
export OPENWEATHER_API_KEY=your_actual_key_here
```

## Running the application

```bash
# either
python app.py
# or
FLASK_APP=app flask run
```

Then open http://localhost:5000 in your browser. Enter a city name and submit the
form to see the current temperature and weather icon.

## Testing

```bash
python -m pytest
```

Tests are located in `Weather/tests/test_app.py` and cover basic form rendering
and error conditions (the network request is monkey‑patched during testing).

## Notes

* The API call in `app.py` uses a 5‑second timeout and raises a custom
  `WeatherError` for any problems.
* The project is deliberately simple; feel free to extend it with caching,
  additional endpoints, or a richer frontend.

---

## License

This example code is provided without warranty and may be used freely for
educational purposes.
