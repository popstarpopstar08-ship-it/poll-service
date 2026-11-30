from typing import Optional
import httpx
from repository.database import config
from api.model.user_response import UserResponse


async def get_user_by_id(user_id: int) -> Optional[UserResponse]:
    url: str = f"{config.USER_SERVICE_BASE_URL}/user/{user_id}"

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url)

        if response.status_code == 404:
            return None

        response.raise_for_status()

        data = response.json()

        return UserResponse(user_id=data["user_id"],is_registered=data["is_registered"])