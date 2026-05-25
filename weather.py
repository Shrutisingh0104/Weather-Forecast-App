import requests
import tkinter as tk
from tkinter import messagebox

API_KEY = "ca4fb45efc106313a9581af832ba6d10"


def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showwarning("Warning", "Please enter city name")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:

        city_name = data["name"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        result_label.config(
            text=f"""
📍 City: {city_name}

🌡 Temperature: {temp}°C

☁ Weather: {weather.title()}

💧 Humidity: {humidity}%
"""
        )

    else:
        messagebox.showerror("Error", "City not found!")


root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("500x550")
root.config(bg="#4DA8DA")

title = tk.Label(
    root,
    text="🌤 Weather Forecast App",
    font=("Helvetica", 22, "bold"),
    bg="#4DA8DA",
    fg="white"
)
title.pack(pady=20)


city_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=25,
    justify="center"
)
city_entry.pack(pady=15)


search_button = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 14, "bold"),
    bg="#F4D160",
    padx=10,
    pady=5,
    command=get_weather
)
search_button.pack(pady=10)


result_label = tk.Label(
    root,
    text="Enter city name above ⬆",
    font=("Arial", 16),
    bg="white",
    width=30,
    height=12,
    relief="ridge"
)
result_label.pack(pady=30)

root.mainloop()