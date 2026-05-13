import httpx
import asyncio
from config import GOOGLE_API_KEY, BASE_URL

# search place process

FIELDS = ",".join([
    "places.displayName",
    "places.formattedAddress",
    "places.rating",
    "places.userRatingCount",
    "places.websiteUri",
    "places.nationalPhoneNumber",
    "places.googleMapsUri"
])

# Function will search out for the places which is placed in the query
async def search_places(query: str):
    url = f"{BASE_URL}"
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": GOOGLE_API_KEY,
        "X-Goog-FieldMask": FIELDS
    }

    payload = {
        "textQuery": query
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(
            url, headers= headers, json = payload)
        data = response.json()
        response.raise_for_status()
        return data.get("places", [])
    
# async def process_places(query: str):
#     places = await search_plaecs(query)

#     cleaned = []
#     print(places)

