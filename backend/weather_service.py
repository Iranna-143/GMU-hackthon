
import re

import httpx


class WeatherServiceError(Exception):
    pass


async def get_weather_by_pincode(pincode: str):
    """
    Convert an Indian PIN code into coordinates and retrieve
    current temperature and relative humidity.
    """

    pincode = pincode.strip()

    if not re.fullmatch(r"\d{6}", pincode):
        raise WeatherServiceError(
            "Please enter a valid 6-digit Indian PIN code."
        )

    timeout = httpx.Timeout(15.0)

    async with httpx.AsyncClient(timeout=timeout) as client:

        # Step 1: Find coordinates using the PIN code
        location_url = (
            f"https://api.zippopotam.us/in/{pincode}"
        )

        try:
            location_response = await client.get(location_url)

            if location_response.status_code == 404:
                raise WeatherServiceError(
                    "PIN code was not found."
                )

            location_response.raise_for_status()
            location_data = location_response.json()

        except WeatherServiceError:
            raise

        except (httpx.HTTPError, ValueError) as error:
            raise WeatherServiceError(
                "Unable to retrieve location information."
            ) from error

        places = location_data.get("places", [])

        if not places:
            raise WeatherServiceError(
                "No location information was found for this PIN code."
            )

        # Use the first place returned for this PIN code.
        place = places[0]

        try:
            latitude = float(place["latitude"])
            longitude = float(place["longitude"])
        except (KeyError, TypeError, ValueError) as error:
            raise WeatherServiceError(
                "Location coordinates are unavailable."
            ) from error

        place_name = place.get("place name", "Unknown")
        state = place.get("state", "Unknown")

        # Step 2: Retrieve current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m"
            ),
            "timezone": "auto",
        }

        try:
            weather_response = await client.get(
                weather_url,
                params=weather_params
            )

            weather_response.raise_for_status()
            weather_data = weather_response.json()

        except (httpx.HTTPError, ValueError) as error:
            raise WeatherServiceError(
                "Unable to retrieve current weather."
            ) from error

        current = weather_data.get("current", {})

        temperature = current.get("temperature_2m")
        humidity = current.get("relative_humidity_2m")

        if temperature is None or humidity is None:
            raise WeatherServiceError(
                "Current temperature or humidity is unavailable."
            )

        return {
            "temperature": float(temperature),
            "humidity": float(humidity),
            "place": place_name,
            "state": state,
            "pincode": pincode,
        }
