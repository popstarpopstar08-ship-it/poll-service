from typing import Optional, List

from pydantic import BaseModel, Field


class QuestionOption(BaseModel):
    option_id: Optional[int] = None
    option_text: str


class Question(BaseModel):
    question_id: Optional[int] = None
    title: str
    options: List[QuestionOption] = Field(min_length=4,max_length=4)