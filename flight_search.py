import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
load_dotenv()

URL = "https://test.api.amadeus.com/v1/reference-data/locations/cities"
URL_GET = os.getenv("URL_ENDPOINT")
URL_TOKEN = "https://test.api.amadeus.com/v1/security/oauth2/token"
user = os.getenv("SHEETY_USERNAME")
password = os.getenv("SHEETY_PASSWORD")
authorization = HTTPBasicAuth(user, password)

class FlightSearch:

    def get_destination_code(self, city_name):
        # Return "TESTING" for now to make sure Sheety is working. Get TEQUILA API data later.
        headers = {
            "Authorization": "Basic bnVsbDpudWxs"
        }
        response2 = requests.get(URL_GET, headers=headers, auth=authorization)
        data2 = response2.json()
        cities = data2["prices"]
        city_names = []
        for item in cities:
            city_names.append(item['city'])

        auth_token = os.getenv("ACCESS_TOKEN")
        headers = {
            'accept': 'application/vnd.amadeus+json',
            "Authorization": f"Bearer {auth_token}"
        }
        for city in cities:
            params = {
                "keyword": f"{city['city']}"
            }
            response = requests.get(URL, headers=headers, params=params)
            data5 = response.json()
            city_code = data5["data"][0]["iataCode"]
            print(city_code)
        # return city_code



    def _get_new_token(self):
        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        data = {
            "grant_type":"client_credentials",
            "client_id": f"{os.getenv('API_KEY_AMADEUS')}",
            "client_secret": f"{os.getenv('API_SECRET_AMADEUS')}",
        }

        response3 = requests.post(URL_TOKEN, data= data, headers=headers)
        print(response3.json())