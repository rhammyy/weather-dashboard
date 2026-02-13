from flask import Flask, render_template, request
import requests

app = Flask(__name__)
API_KEY = "9223dd9146cfa167d9aad40d761e9b1a"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def weather():
    city = request.form.get('city')
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if data.get('cod') != 200:
        return render_template('index.html', error=True)
    
    weather_data = {
        'city': data['name'],
        'country': data['sys']['country'],
        'temp': data['main']['temp'],
        'feels_like': data['main']['feels_like'],
        'description': data['weather'][0]['description'],
        'humidity': data['main']['humidity'],
        'wind_speed': data['wind']['speed']
    }
    
    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)