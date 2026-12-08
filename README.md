# Python-Weather-App
Python Weather App using Live OpenWeatherMap API
# 🌦️ Python Weather App

A Python-based Weather Application that fetches real-time weather information using the OpenWeatherMap API.

## 🚀 Features

- Live city temperature
- Humidity information
- Weather conditions
- Feels-like temperature
- Wind speed
- 5-Day Weather Forecast
- Save weather report in a text file
- City-based weather search

## 🛠️ Technologies Used

- Python
- Requests Library
- OpenWeatherMap API
- JSON
- Python Dotenv

## 📂 Project Structure

```text
Weather_App/
│
├── main.py
├── weather.py
├── config.py
├── .env
├── .gitignore
├── requirements.txt
│
└── output/
    └── weather_report.txt
```

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open Project Folder

```bash
cd Python-Weather-App
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file:

```env
OPENWEATHER_API_KEY=your_api_key
```

Get your API key from [OpenWeatherMap](https://openweathermap.org/api).

### 5. Run Application

```bash
python main.py
```

## 📊 Output

The application displays:
- Current Temperature
- Humidity
- Weather Condition
- Wind Speed
- 5-Day Forecast

It also saves the weather report in a text file.

## 🎯 Project Purpose

This project demonstrates Python programming, API integration, HTTP requests, JSON handling, and file handling.
