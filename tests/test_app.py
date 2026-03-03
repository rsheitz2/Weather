import os
import pytest
# import the application module directly since tests are run from the
# project directory; the package name would be the current directory,
# which causes import issues.
import app as weather_app


@pytest.fixture(autouse=True)
def ensure_api_key(monkeypatch):
    # provide a dummy key to avoid missing-variable errors; requests
    # will be blocked by monkeypatching get_weather in tests that
    # actually call it.
    monkeypatch.setenv("OPENWEATHER_API_KEY", "test")


@pytest.fixture

def client():
    weather_app.app.config["TESTING"] = True
    with weather_app.app.test_client() as c:
        yield c


def test_get_index(client):
    rv = client.get("/")
    assert rv.status_code == 200
    assert b"Weather Checker" in rv.data


def test_post_no_city(client):
    rv = client.post("/", data={})
    assert b"Please enter a city name" in rv.data


def test_post_with_units(client, monkeypatch):
    # ensure the units argument is forwarded properly
    captured = {}
    def fake_get_weather(city, units="metric"):
        captured['city'] = city
        captured['units'] = units
        return {'temp': 75, 'icon': '01d'}
    monkeypatch.setattr(weather_app, "get_weather", fake_get_weather)

    rv = client.post("/", data={"city": "Paris", "units": "imperial"})
    assert rv.status_code == 200
    assert b"Temperature" in rv.data
    assert captured['city'] == "Paris"
    assert captured['units'] == "imperial"


def test_post_invalid_city(client, monkeypatch):
    # simulate API failure
    def fake_get_weather(city, units="metric"):
        raise weather_app.WeatherError("not found")
    monkeypatch.setattr(weather_app, "get_weather", fake_get_weather)
    rv = client.post("/", data={"city": "Nowhere"})
    assert b"not found" in rv.data

