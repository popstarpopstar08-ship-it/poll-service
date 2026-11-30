from typing import Optional, List
from databases.interfaces import Record
from model.answer import Answer
from repository.database import database


TABLE_NAME = "answers"


async def get_answer_by_user_and_question(user_id: int,question_id: int) -> Optional[Answer]:
    query: str = f"""SELECT * FROM {TABLE_NAME} WHERE user_id = :user_id AND question_id = :question_id"""

    values = {
        "user_id": user_id,
        "question_id": question_id
    }
    record: Optional[Record] = await database.fetch_one(query=query,values=values)

    if record:
        return Answer(**dict(record))

    return None

async def create_answer(answer: Answer) -> Optional[int]:
    async with database.transaction():
        query: str = """SELECT question_id FROM questions WHERE question_id = :question_id FOR UPDATE"""

        values = {
            "question_id": answer.question_id
        }

        question: Optional[Record] = await database.fetch_one(query=query,values=values)

        if not question:
            return None

        query: str = """SELECT option_id FROM question_options WHERE question_id = :question_id AND option_id = :option_id"""

        values = {
            "question_id": answer.question_id,
            "option_id": answer.option_id
        }

        option: Optional[Record] = await database.fetch_one(query=query,values=values)

        if not option:
            return None

        query: str = f"""INSERT INTO {TABLE_NAME} (user_id,question_id,option_id) VALUES (:user_id,:question_id,:option_id) """

        values = {
            "user_id": answer.user_id,
            "question_id": answer.question_id,
            "option_id": answer.option_id
        }

        answer_id = await database.execute(query=query,values=values)

    return answer_id


async def get_answer_by_id(answer_id: int) -> Optional[Answer]:
    query: str = f"""SELECT * FROM {TABLE_NAME} WHERE answer_id = :answer_id"""

    values = {
        "answer_id": answer_id
    }

    record: Optional[Record] = await database.fetch_one(query=query,values=values)

    if record:
        return Answer(**dict(record))

    return None

async def update_answer(answer_id: int,option_id: int) -> Optional[Answer]:
    async with database.transaction():
        answer: Optional[Answer] = await get_answer_by_id(answer_id)

        if not answer:
            return None

        query: str = """SELECT question_id FROM questions WHERE question_id = :question_id FOR UPDATE"""

        values = {
            "question_id": answer.question_id
        }

        question: Optional[Record] = await database.fetch_one(query=query,values=values)

        if not question:
            return None

        answer = await get_answer_by_id(answer_id)

        if not answer:
            return None

        query: str = """SELECT option_id FROM question_options WHERE question_id = :question_id AND option_id = :option_id"""

        values = {
            "question_id": answer.question_id,
            "option_id": option_id
        }

        option: Optional[Record] = await database.fetch_one(query=query,values=values)

        if not option:
            return None

        query: str = f"""UPDATE {TABLE_NAME} SET option_id = :option_id WHERE answer_id = :answer_id"""

        values = {
            "answer_id": answer_id,
            "option_id": option_id
        }

        await database.execute(query=query,values=values)

        return await get_answer_by_id(answer_id)


async def delete_answer_by_id(answer_id: int) -> str:
    query: str = f"""DELETE FROM {TABLE_NAME} WHERE answer_id = :answer_id"""

    values = {
        "answer_id": answer_id
    }

    await database.execute(query=query,values=values)

    return "Answer deleted"

async def delete_answers_by_user_id(user_id: int) -> str:
    query: str = f"""DELETE FROM {TABLE_NAME} WHERE user_id = :user_id"""

    values = {
        "user_id": user_id
    }

    await database.execute(query=query,values=values)

    return "User answers deleted"

async def get_answers_by_user_id(user_id: int) -> List[Answer]:
    query: str = f"""SELECT * FROM {TABLE_NAME} WHERE user_id = :user_id ORDER BY question_id"""

    values = {
        "user_id": user_id
    }

    records = await database.fetch_all(query=query,values=values)

    return [Answer(**dict(record)) for record in records]

async def get_user_answers_count(user_id: int) -> int:
    query: str = f"""SELECT COUNT(*) FROM {TABLE_NAME} WHERE user_id = :user_id"""

    values = {
        "user_id": user_id
    }

    return await database.fetch_val(query=query,values=values)