city = input("Enter city name: ")

weather_data = {
    "Chennai": "Sunny, 34°C",
    "Hyderabad": "Cloudy, 30°C",
    "Delhi": "Rainy, 28°C"
}

if city in weather_data:
    print("Weather in", city, ":", weather_data[city])

else:
    print("Weather data not available")
