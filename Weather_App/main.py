
from weather import (
    get_current_weather,
    get_forecast,
    display_weather,
    display_forecast,
    save_report
)

def main():

    print("\n********************************")
    print("       PYTHON WEATHER APP")
    print("********************************")

    city = input("\nEnter City Name: ").strip()

    if not city:
        print("Please enter a city name!")
        return

    try: 
        print("\nFetching live weather data...")
        current_data = get_current_weather(city)
        forecast_data = get_forecast(city)
        display_weather(current_data)
        display_forecast(forecast_data)
        save_report(current_data, forecast_data)

    except ValueError as error:
        print(f"\nError: {error}")

    except Exception as error:
        print(f"\nSomething went wrong: {error}")


if __name__ == "__main__":
    main()
