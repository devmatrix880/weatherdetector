from django.shortcuts import render
import requests
from django.conf import settings

# Create your views here.
def index(request):
    if request.method == 'GET':
        return render(request, 'index.html', {
        'weather_class': 'default'
    })
    if request.method == 'POST':
        message = ""
        temperature = None
        condition = None
        icon = None
        humidity = None
        wind = None
        feels_like = None
        weather_class = ""
        city = request.POST['city']
        api_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.API_KEY}"
        response = requests.get(api_url)
        data = response.json()
        if response.status_code == 200:
            temperature = data['main']['temp']
            feels_like = data['main']['feels_like']
            feels_like = feels_like - 273.15
            feels_like = round(feels_like, 2)
            temperature = temperature - 273.15
            temperature = round(temperature, 2)
            condition = data['weather'][0]['main']
            if condition == "Clear":
                weather_class = "clear"

            elif condition == "Clouds":
                weather_class = "clouds"

            elif condition in ["Rain", "Drizzle", "Thunderstorm"]:
                weather_class = "rain"

            else:
                weather_class = "default"
            icon = data['weather'][0]['icon']
            humidity = data['main']['humidity']
            wind = data['wind']['speed']
            wind = wind * 3.6
            wind = round(wind, 2)
        else:
            message = "City not found"
            temperature = None
            condition = None
            humidity = None
            wind = None
            icon = None
            feels_like = None
            weather_class = "default"
        
        

    return render(request, 'index.html', {
        'city':city,
        'temperature' : temperature,
        'condition' : condition,
        'icon': icon,
        'humidity' : humidity,
        'wind' : wind,
        'message': message,
        'feels_like': feels_like,
        'weather_class': weather_class
        })

