#45743ebcfcd123226cd6167e70a8cbf4
from flask import Flask, render_template, request, jsonify, send_from_directory

# добавить эту функцию для отдачи статики
import requests
base_url = "https://api.openweathermap.org/data/2.5/weather"
api_key = "45743ebcfcd123226cd6167e70a8cbf4"
app = Flask(__name__)

@app.route('/weather')
def weather():

    
    city_name = request.args.get('city')

    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric',
        'lang': 'en'
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if data.get("cod") != 200:
        return jsonify({"error": "City not found"})

    processed = {
        'city': data['name'],
        'country': data['sys']['country'],
        'temperature': round(data['main']['temp'], 1),
        'humidity': data['main']['humidity'],
        'wind_speed': data['wind']['speed'],
        'weather_description': data['weather'][0]['description']
    }

    return jsonify(processed)


@app.route('/')
def home():
    return render_template('main.html')

if __name__ == '__main__':
    # Запуск на 127.0.0.1:8888
    app.run(host='127.0.0.1', port=8080)


@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

