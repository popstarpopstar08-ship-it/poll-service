from typing import List
from pydantic import BaseModel
from model.question import QuestionOption


class OptionStatistics(QuestionOption):
    answers_count: int


class QuestionStatistics(BaseModel):
    question_id: int
    title: str
    options: List[OptionStatistics]
    total_answers: int