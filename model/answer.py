from typing import Optional
from pydantic import BaseModel, Field


class Answer(BaseModel):
    answer_id: Optional[int] = None
    user_id: int
    question_id: int
    option_id: int = Field(gt=0)