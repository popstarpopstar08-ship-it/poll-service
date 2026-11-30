from typing import Optional, List
from model.answer import Answer
from repository import answer_repository, question_repository
from api.internalApi import user_service_api


async def create_answer(answer: Answer) -> Optional[int]:
    question = await question_repository.get_question_by_id(answer.question_id)

    if not question:
        return None

    user = await user_service_api.get_user_by_id(answer.user_id)

    if not user:
        return None

    if not user.is_registered:
        return None

    existing_answer: Optional[Answer] = await answer_repository.get_answer_by_user_and_question(answer.user_id,answer.question_id)

    if existing_answer:
        return None

    return await answer_repository.create_answer(answer)

async def get_answer_by_id(answer_id: int) -> Optional[Answer]:
    answer: Optional[Answer] = await answer_repository.get_answer_by_id(answer_id)

    if not answer:
        return None

    return answer

async def get_user_answers_count(user_id: int) -> Optional[int]:
    user = await user_service_api.get_user_by_id(user_id)

    if not user:
        return None

    return await answer_repository.get_user_answers_count(user_id)

async def get_answers_by_user_id(user_id: int) -> Optional[List[Answer]]:
    user = await user_service_api.get_user_by_id(user_id)

    if not user:
        return None

    return await answer_repository.get_answers_by_user_id(user_id)



async def update_answer(answer_id: int,user_id: int,option_id: int) -> Optional[Answer]:
    answer: Optional[Answer] = await answer_repository.get_answer_by_id(answer_id)

    if not answer:
        return None

    if answer.user_id != user_id:
        return None

    user = await user_service_api.get_user_by_id(user_id)

    if not user:
        return None

    if not user.is_registered:
        return None

    if option_id <= 0:
        return None

    return await answer_repository.update_answer(answer_id,option_id)


async def delete_answer_by_id(answer_id: int,user_id: int) -> Optional[str]:
    answer: Optional[Answer] = await answer_repository.get_answer_by_id(answer_id)

    if not answer:
        return None

    if answer.user_id != user_id:
        return None

    return await answer_repository.delete_answer_by_id(answer_id)

async def delete_answers_by_user_id(user_id: int) -> str:
    return await answer_repository.delete_answers_by_user_id(user_id)