from pydantic import BaseModel


class UserResponse(BaseModel):
    user_id: int
    is_registered: bool