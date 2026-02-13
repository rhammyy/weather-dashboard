import tkinter as tk
from tkinter import ttk
import requests

API_KEY = "9223dd9146cfa167d9aad40d761e9b1a"

def get_weather():
    city = city_entry.get()
    
    if not city:
        result_label.config(text="Please enter a city name")
        return
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if data.get('cod') != 200:
        result_label.config(text=f"Error: {data.get('message', 'City not found')}")
        return
    
    # Extract data
    city_name = data['name']
    country = data['sys']['country']
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    description = data['weather'][0]['description']
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']
    
    # Display results
    result_text = f"""
    📍 {city_name}, {country}
    
    🌡️ Temperature: {temp}°C
    🤔 Feels like: {feels_like}°C
    ☁️ Conditions: {description.capitalize()}
    💧 Humidity: {humidity}%
    💨 Wind Speed: {wind_speed} m/s
    """
    
    result_label.config(text=result_text)

# Create main window
root = tk.Tk()
root.title("Weather Dashboard")
root.geometry("400x400")
root.config(bg="#2C3E50")

# Title
title = tk.Label(root, text="🌤️ Weather Dashboard", font=("Arial", 20, "bold"), 
                 bg="#2C3E50", fg="white")
title.pack(pady=20)

# City input
input_frame = tk.Frame(root, bg="#2C3E50")
input_frame.pack(pady=10)

city_entry = tk.Entry(input_frame, font=("Arial", 14), width=20)
city_entry.pack(side=tk.LEFT, padx=5)

search_btn = tk.Button(input_frame, text="Search", font=("Arial", 12), 
                       command=get_weather, bg="#3498DB", fg="white", 
                       cursor="hand2", relief=tk.FLAT, padx=20)
search_btn.pack(side=tk.LEFT)

# Results display
result_label = tk.Label(root, text="Enter a city to get started!", 
                       font=("Arial", 12), bg="#2C3E50", fg="white", 
                       justify=tk.LEFT)
result_label.pack(pady=30)

# Run the app
root.mainloop()