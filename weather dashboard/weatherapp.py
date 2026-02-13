import requests

API_KEY = "9223dd9146cfa167d9aad40d761e9b1a"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    return data

def display_weather(data):
    # Check if city was found
    if data.get('cod') != 200:
        print(f"\nError: {data.get('message', 'City not found')}")
        return
    
    # Extract the useful information
    city = data['name']
    country = data['sys']['country']
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    description = data['weather'][0]['description']
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']
    
    # Display it nicely
    print(f"\n{'='*40}")
    print(f"Weather in {city}, {country}")
    print(f"{'='*40}")
    print(f"Temperature: {temp}°C")
    print(f"Feels like: {feels_like}°C")
    print(f"Conditions: {description.capitalize()}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")
    print(f"{'='*40}\n")

# Main program with loop
print("=" * 40)
print("      WEATHER DASHBOARD")
print("=" * 40)

while True:
    city_name = input("\nEnter a city name (or 'quit' to exit): ")
    
    if city_name.lower() == 'quit':
        print("\nThanks for using Weather Dashboard!")
        break
    
    weather_data = get_weather(city_name)
    display_weather(weather_data)