
import requests
from config import API_KEY

BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_current_weather(city):

    url = f"{BASE_URL}/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=15)

    if response.status_code == 404:
        raise ValueError("City not found!")

    response.raise_for_status()
    return response.json()


def get_forecast(city):
    url = f"{BASE_URL}/forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    return response.json()


def display_weather(data):

    city = data["name"]
    country = data["sys"]["country"]

    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]

    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"] * 3.6

    print("\n========== CURRENT WEATHER ==========")
    print(f"City: {city}, {country}")
    print(f"Temperature: {temperature} °C")
    print(f"Feels Like: {feels_like} °C")
    print(f"Humidity: {humidity}%")
    print(f"Weather: {description}")
    print(f"Wind Speed: {wind_speed:.2f} km/h")
    print("=====================================")


def display_forecast(data):
    print("\n========== 5 DAY FORECAST ==========")
    daily_data = {}

    for item in data["list"]:

        date = item["dt_txt"].split(" ")[0]

        # Select one forecast for each day
        if date not in daily_data:
            daily_data[date] = item

    for date, item in list(daily_data.items())[:5]:

        temp = item["main"]["temp"]
        humidity = item["main"]["humidity"]
        description = item["weather"][0]["description"]

        print(f"\nDate: {date}")
        print(f"Temperature: {temp} °C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {description}")


def save_report(data, forecast):

    import os
    os.makedirs("output", exist_ok=True)
    file_path = "output/weather_report.txt"

    with open(file_path, "w", encoding="utf-8") as file:

        file.write("WEATHER REPORT\n")
        file.write("====================\n")

        file.write(f"City: {data['name']}\n")
        file.write(f"Temperature: {data['main']['temp']} °C\n")
        file.write(f"Humidity: {data['main']['humidity']}%\n")
        file.write(
            f"Weather: {data['weather'][0]['description']}\n"
        )

        file.write("\n5 DAY FORECAST\n")
        daily_data = {}

        for item in forecast["list"]:
            date = item["dt_txt"].split(" ")[0]

            if date not in daily_data:
                daily_data[date] = item

        for date, item in list(daily_data.items())[:5]:
            file.write(
                f"\n{date}: {item['main']['temp']} °C, "
                f"{item['weather'][0]['description']}\n"
            )

    print("\nWeather report saved successfully!")
    print(f"File: {file_path}")
