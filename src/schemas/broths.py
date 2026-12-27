from typing import Any, Dict
from pydantic import BaseModel
from src.schemas.main import response_403


class Broths(BaseModel):
    id: int
    name: str
    price: int
    imageInactive: str
    imageActive: str
    description: str


response_200: Dict[str, Any] = {
    "description": "A list of broths",
    "content": {
        "application/json": {
            "example": [
                {
                    "id": "1",
                    "imageInactive": "https://example.com/salt/inactive.svg",
                    "imageActive": "https://example.com/salt/active.svg",
                    "name": "Salt",
                    "description": "Simple like the seawater, nothing more",
                    "price": 10,
                }
            ]
        }
    },
}


get_responses: Dict[int, Dict[str, Any]] = {
    200: response_200,
    403: response_403,
}
