# ------------------------------------------------ EL PYTHONCITO XD 🐍🐍🐍🐍!!!!
import requests
from twilio.rest import Client
import os


# -------------- API OPEN WEATHER MAP 🌐
API_KEY = os.environ.get("OWM_API_KEY")                               # Your API KEY (Open Weather)
MY_LAT = 54.497559                                                    # Your Latitude
MY_LONG = 86.918861                                                   # Your Longitude
url = "http://api.openweathermap.org/data/2.5/forecast"               # End point Open Weather Map

parameters = {                                                        # Parameters dict
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": API_KEY,
    "cnt":4
}

# ----------- API TWILIO 🌐
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")

response = requests.get(url=url, params=parameters)
data = response.json()

id_list = [i["weather"][0]["id"] for i in data["list"]]

will_rain = False
for i in id_list:
    if i < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        from_='whatsapp:{TWILIO_NUMBER}',
        body="Hello It's Pythoncito XD🐍!!!!.\n"
             "It's going to rain 🌧️.\n"
             "Remember to bring an umbrella ☔.\n\n"
             "Just keep going 😎!!!!",
        to='whatsapp:{YOUR_PHONE_NUMBER}'
    )