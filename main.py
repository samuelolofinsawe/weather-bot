import requests
from dotenv import load_dotenv
import os
from twilio.rest import Client
load_dotenv()
api=os.getenv("API")

lat=3.4024
lon=6.7148
my_parameters={
    "lat":lat,
    "lon":lon,
    "appid":api,
    "cnt":4,
}
url="https://api.openweathermap.org/data/2.5/forecast"
response = requests.get(url,params=my_parameters,verify=False)
print(response.raise_for_status())
weather_data=response.json()
weather_id=response.json()["list"][0]["weather"][0]["id"]
will_rain=False
for hour_data in weather_data["list"]:
    condition=hour_data["weather"][0]["id"]
    if condition < 700:
        will_rain=True

if will_rain:
    print("You may need to carry an umbrella")
else:
    print("You dont need an umbrella")
account_sid=os.getenv("ACCOUNT_SID")
auth_token=os.getenv("AUTH_TOKEN")
client = Client(account_sid,auth_token)

message = client.messages.create(
    to="whatsapp:+2349137768526",
    from_="whatsapp:+14155238886",
    body="☔ It might rain today. Don’t forget your umbrella!",
)
print(message.body)

