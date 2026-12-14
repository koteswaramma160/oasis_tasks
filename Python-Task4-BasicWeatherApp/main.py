import tkinter as tk
from tkinter import messagebox
import urllib.request
import urllib.parse
import json


def search_location():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Warning", "Please enter a location.")
        return

    try:
        encoded_city = urllib.parse.quote(city)

        url = (
            "https://geocoding-api.open-meteo.com/v1/search"
            f"?name={encoded_city}&count=1&language=en&format=json"
        )

        with urllib.request.urlopen(url, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        if "results" not in data or not data["results"]:
            messagebox.showerror("Error", "Location not found.")
            return

        place = data["results"][0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        get_weather(latitude, longitude, place)

    except Exception as error:
        messagebox.showerror(
            "Connection Error",
            f"Unable to find location.\n{error}"
        )


def get_weather(latitude, longitude, place):
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}&longitude={longitude}"
            "&current=temperature_2m,relative_humidity_2m,"
            "apparent_temperature,weather_code,wind_speed_10m"
            "&timezone=auto"
        )

        with urllib.request.urlopen(url, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        current = data["current"]

        conditions = {
            0: "Clear Sky",
            1: "Mainly Clear",
            2: "Partly Cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Foggy",
            51: "Light Drizzle",
            53: "Drizzle",
            55: "Heavy Drizzle",
            61: "Light Rain",
            63: "Moderate Rain",
            65: "Heavy Rain",
            71: "Light Snow",
            73: "Snow",
            75: "Heavy Snow",
            80: "Rain Showers",
            81: "Moderate Showers",
            82: "Heavy Showers",
            95: "Thunderstorm"
        }

        condition = conditions.get(
            current["weather_code"],
            "Weather information unavailable"
        )

        location = place.get("name", "Unknown")
        country = place.get("country", "")

        result_label.config(
            text=f"{location}, {country}\n\n"
                 f"Temperature: {current['temperature_2m']} °C\n"
                 f"Condition: {condition}\n"
                 f"Feels Like: {current['apparent_temperature']} °C\n"
                 f"Humidity: {current['relative_humidity_2m']}%\n"
                 f"Wind Speed: {current['wind_speed_10m']} km/h\n"
                 f"Last Updated: {current['time']}"
        )

    except Exception as error:
        messagebox.showerror(
            "Weather Error",
            f"Unable to retrieve weather information.\n{error}"
        )


def clear_search():
    city_entry.delete(0, tk.END)
    result_label.config(text="Weather details will appear here.")
    city_entry.focus()


root = tk.Tk()
root.title("Basic Weather App")
root.geometry("430x480")
root.resizable(False, False)
root.configure(bg="#eaf3f8")

heading = tk.Label(
    root,
    text="Basic Weather App",
    font=("Arial", 22, "bold"),
    bg="#eaf3f8",
    fg="#174a6e"
)
heading.pack(pady=25)

city_entry = tk.Entry(
    root,
    font=("Arial", 13),
    justify="center",
    width=28
)
city_entry.pack(pady=10, ipady=7)

search_button = tk.Button(
    root,
    text="Check Weather",
    font=("Arial", 11, "bold"),
    bg="#1976a5",
    fg="white",
    width=18,
    command=search_location
)
search_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="Weather details will appear here.",
    font=("Arial", 11),
    bg="white",
    fg="#174a6e",
    justify="left",
    padx=15,
    pady=15,
    width=38,
    height=12,
    anchor="w"
)
result_label.pack(pady=15)

clear_button = tk.Button(
    root,
    text="Clear",
    font=("Arial", 10),
    width=12,
    command=clear_search
)
clear_button.pack(pady=5)

root.mainloop()