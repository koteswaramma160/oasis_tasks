### 3. Basic Weather App

**Description:**

A Python-based desktop application that allows users to search for a city or supported location and view its current weather information.

**Features:**
- Search weather information by city or location name.
- Automatically retrieves the location's latitude and longitude using the Open-Meteo Geocoding API.
- Displays current temperature in Celsius.
- Shows weather conditions such as clear sky, cloudy, rain, snow, and thunderstorms.
- Displays feels-like temperature.
- Shows relative humidity and wind speed.
- Displays the last updated weather time.
- Provides error messages for invalid locations and connection issues.
- Includes a Clear button to reset the search.

**Technologies Used:**
- Python
- Tkinter – Graphical User Interface
- urllib – HTTP requests
- JSON – Processing API responses
- Open-Meteo Geocoding API – Location search
- Open-Meteo Weather API – Current weather information

**How to Run:**

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Run the following command:

```bash
py main.py
```

**Note:** An active internet connection is required to retrieve weather information. No API key or external Python package installation is required.