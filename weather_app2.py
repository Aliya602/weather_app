import requests
import json
from colorama import Fore, Style, init
init()

API_KEY = 'API KEY'  # Replace with your OpenWeatherMap API key
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather'
FAVIOURITE_CITIES = 'favourite_cities.json'

# Function to get weather emoji based on weather condition ID
def get_weather_emoji(weather_id):
   if weather_id < 300:
        return '⛈️'  # Thunderstorm
   elif weather_id < 600:
        return '🌧️'  # Drizzle 
   elif weather_id < 700:
        return '❄️'  # Snow 
   elif weather_id < 800:
        return '🌫️'  # Atmosphere (fog, mist, etc.)
   elif weather_id == 800:
        return '☀️'  # Clear)
   else:
        return '☁️'  # Clouds
# Function to load favourite cities from a JSON file  
def load_favourite_cities():
    try:
        with open(FAVIOURITE_CITIES, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return [] # If the file doesn't exist, return an empty list
    except Exception as e:
        print(Fore.RED + f"Error loading favourite cities: {e}" + Style.RESET_ALL)
        return []
    
favorites = load_favourite_cities()

# Function to save favourite cities to a JSON file
def save_favourite_cities(favourite_cities):
    try:
        with open(FAVIOURITE_CITIES, 'w') as f:
            json.dump(favourite_cities, f, indent=2)
    except Exception as e:
        print(Fore.RED + f"Error saving favourite cities: {e}" + Style.RESET_ALL)

print('==' * 20)
print(Fore.CYAN + 'Welcome to the Weather App!' + Style.RESET_ALL)
print('==' * 20)
print('Commands:')
print(' - Enter a city name to get the current weather information.')
print(' - "quit" to exit the application.')
print(' - "favourites_cities" to view your list of favourite cities.')
print(' - "add_favourite" to add a city to your favourites list.')
print(' - "remove_favourite" to remove a city from your favourites list.')

# Main loop to interact with the user
while True:
    city = input('\nEnter the city name (e.g., London,UK): ')
    if city.lower() == 'quit':
        confirmation = input('Are you sure you want to exit? (yes/no): ')
        if confirmation.lower() == 'yes':
            print(Fore.RED + 'Goodbye!' + Style.RESET_ALL)
            break
    elif city.lower() == 'favourites_cities':
        if not favorites:
            print(Fore.YELLOW + 'You have no favourite cities yet.' + Style.RESET_ALL)
            continue
        else:
            print(Fore.CYAN + 'Your favourite cities:' + Style.RESET_ALL)
            for i, fav_city in enumerate(favorites, 1):
                print(f" - {i}. {fav_city}")
        continue
    elif city.lower() == 'add_favourite':
        fav_city = input('Enter the city name to add to your favourites: ')
        if fav_city not in favorites:
            favorites.append(fav_city)
            save_favourite_cities(favorites)
            print(Fore.GREEN + f"{fav_city} added to your favourite cities." + Style.RESET_ALL)

        else:
            print(Fore.YELLOW + f"{fav_city} is already in your favourite cities." + Style.RESET_ALL)
            continue
    elif city.lower() == 'remove_favourite':
        fav_city = input('Enter the city name to remove from your favourites: ')
        if fav_city in favorites:
            favorites.remove(fav_city)
            save_favourite_cities(favorites)
            print(Fore.GREEN + f"{fav_city} removed from your favourite cities." + Style.RESET_ALL)
            continue
        else:
            print(Fore.RED + f"{fav_city} is not in your favourite cities." + Style.RESET_ALL)
            continue
        
    if not city:
        print(Fore.RED + 'Please enter a valid city name.' + Style.RESET_ALL)
        continue
 # Construct the API URL with the city name and API key
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
# Check if the API request was successful
    if response.status_code == 200:
        data = response.json()
# Extract relevant weather information from the API response
        temperature = data['main']['temp']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather_id = data['weather'][0]['id']
        emoji = get_weather_emoji(weather_id)

# Display the weather information to the user

        print(Fore.GREEN + Style.BRIGHT + f"Weather in {city}:" + Style.RESET_ALL)
        print(f"Temperature: {temperature}°C")
        print(f"Wind Speed: {wind_speed} m/s")
        print(f"Conditions: {description} {emoji}")
        print(f"Humidity: {humidity}%\n")


 # Ask the user if they want to add the city to their favourites list
        add_fav = input('Do you want to add this city to your favourites? (yes/no): ')
        if add_fav.lower() == 'yes':
            if city not in favorites:
                favorites.append(city)
                save_favourite_cities(favorites)
                print(Fore.GREEN + f"{city} added to your favourite cities." + Style.RESET_ALL)
                continue
            else:
                print(Fore.YELLOW + f"{city} is already in your favourite cities." + Style.RESET_ALL)
                continue
        elif add_fav.lower() == 'no':
            print(Fore.CYAN + "Okay, this city was not added to your favourite cities." + Style.RESET_ALL)
        else:
            print(Fore.RED + "Invalid input. Please enter 'yes' or 'no'." + Style.RESET_ALL)
        
    else:
        print(Fore.RED + "City not found. Please check the name and try again." + Style.RESET_ALL)


       
