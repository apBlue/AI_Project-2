import requests

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

def celcius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32	


# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)
grapevine_temp = get_weather(32.95, -96.96)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")
print(f"Grapevine: {grapevine_temp}°C")

# Convert temperatures to Fahrenheit
paris_temp_f = celcius_to_fahrenheit(paris_temp)
london_temp_f = celcius_to_fahrenheit(london_temp)
tokyo_temp_f = celcius_to_fahrenheit(tokyo_temp)
grapevine_temp_f = celcius_to_fahrenheit(grapevine_temp)

print(f"Paris: {paris_temp_f}°F")
print(f"London: {london_temp_f}°F")
print(f"Tokyo: {tokyo_temp_f}°F")
print(f"Grapevine: {grapevine_temp_f}°F")
