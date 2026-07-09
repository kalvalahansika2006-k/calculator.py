import requests

API_KEY = "5c50f7547bbae51abd91a08f9b725017"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

print(data)   # This shows the actual API response

if response.status_code == 200:
    print("\nWeather Report")
    print("Temperature:", data["main"]["temp"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Condition:", data["weather"][0]["description"])
else:
    print("Error:", data["message"])