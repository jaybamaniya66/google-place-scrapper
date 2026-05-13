from services.google_places import search_places
from fastapi import APIRouter
from schema.base_model import placeSchema

router  = APIRouter()

@router.post("/search")
async def search(request: placeSchema ):
    response = await search_places(request.query)
    return {
        "result": response
    }