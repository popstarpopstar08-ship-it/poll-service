from typing import Optional, List
from model.question import Question
from model.question_statistics import QuestionStatistics
from repository import question_repository


async def create_question(question: Question) -> int:
    return await question_repository.create_question(question)


async def get_question_by_id(question_id: int) -> Optional[Question]:
    question: Optional[Question] = await question_repository.get_question_by_id(question_id)
    if not question:
        return None
    return question


async def get_all_questions() -> List[Question]:
    return await question_repository.get_all_questions()

async def update_question(question_id: int,question: Question) -> Optional[Question]:
    existing_question: Optional[Question] = await question_repository.get_question_by_id(question_id)

    if not existing_question:
        return None

    answers_count: int = await question_repository.get_question_answers_count(question_id)

    if answers_count > 0:
        return None
    return await question_repository.update_question(question_id,question)


async def delete_question_by_id(question_id: int) -> Optional[str]:
    question: Optional[Question] = await question_repository.get_question_by_id(question_id)

    if not question:
        return None

    return await question_repository.delete_question_by_id(question_id)

async def get_question_statistics(question_id: int) -> Optional[QuestionStatistics]:
    statistics: Optional[QuestionStatistics] = await question_repository.get_question_statistics(question_id)

    if statistics is None:
        return None

    return statistics

async def get_all_questions_statistics() -> List[QuestionStatistics]:
    return await question_repository.get_all_questions_statistics()