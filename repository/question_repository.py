from model.question import Question, QuestionOption
from repository.database import database
from typing import Optional, List
from databases.interfaces import Record
from model.question_statistics import QuestionStatistics, OptionStatistics

TABLE_NAME = "questions"


async def create_question(question: Question) -> int:
    async with database.transaction():
        query: str = f"""INSERT INTO {TABLE_NAME} (title) VALUES (:title)"""

        values = {
            "title": question.title
        }

        question_id = await database.execute(query=query,values=values)

        query: str = """
            INSERT INTO question_options (question_id,option_text)
            VALUES (:question_id,:option_text)
        """

        for option in question.options:
            values = {
                "question_id": question_id,
                "option_text": option.option_text
            }

            await database.execute(query=query,values=values)

    return question_id

async def get_question_by_id(question_id: int) -> Optional[Question]:
    query: str = f"""SELECT * FROM {TABLE_NAME} WHERE question_id = :question_id"""

    values = {
        "question_id": question_id
    }

    record: Optional[Record] = await database.fetch_one(query=query,values=values)

    if not record:
        return None

    query: str = """
        SELECT option_id,option_text
        FROM question_options
        WHERE question_id = :question_id
        ORDER BY option_id
    """

    option_records = await database.fetch_all(query=query,values=values)

    options = [QuestionOption(**dict(option)) for option in option_records]

    return Question(
        question_id=record["question_id"],
        title=record["title"],
        options=options
    )

async def get_all_questions() -> List[Question]:
    query: str = f"""SELECT question_id FROM {TABLE_NAME} ORDER BY question_id"""

    records = await database.fetch_all(query=query)

    questions: List[Question] = []

    for record in records:
        question: Optional[Question] = await get_question_by_id(record["question_id"])

        if question is not None:
            questions.append(question)

    return questions

async def update_question(question_id: int,question: Question) -> Optional[Question]:
    async with database.transaction():
        query: str = f"""SELECT question_id FROM {TABLE_NAME} WHERE question_id = :question_id FOR UPDATE"""

        values = {
            "question_id": question_id
        }

        record: Optional[Record] = await database.fetch_one(query=query,values=values)

        if not record:
            return None

        answers_count: int = await get_question_answers_count(question_id)

        if answers_count > 0:
            return None

        query: str = f"""UPDATE {TABLE_NAME} SET title = :title WHERE question_id = :question_id"""

        values = {
            "question_id": question_id,
            "title": question.title
        }

        await database.execute(query=query,values=values)

        query: str = """DELETE FROM question_options WHERE question_id = :question_id"""

        values = {
            "question_id": question_id
        }

        await database.execute(query=query,values=values)

        query: str = """
            INSERT INTO question_options (question_id,option_text)
            VALUES (:question_id,:option_text)
        """

        for option in question.options:
            values = {
                "question_id": question_id,
                "option_text": option.option_text
            }

            await database.execute(query=query,values=values)

        return await get_question_by_id(question_id)


async def get_question_answers_count(question_id: int) -> int:
    query: str = """SELECT COUNT(*) FROM answers WHERE question_id = :question_id"""

    values = {
        "question_id": question_id
    }

    return await database.fetch_val(query=query, values=values)


async def delete_question_by_id(question_id: int) -> str:
    query: str = f"""DELETE FROM {TABLE_NAME} WHERE question_id = :question_id"""

    values = {
        "question_id": question_id
    }

    await database.execute(query=query, values=values)
    return "Question deleted"

async def get_question_statistics(question_id: int) -> Optional[QuestionStatistics]:
    question: Optional[Question] = await get_question_by_id(question_id)

    if not question:
        return None

    query: str = """ SELECT COUNT(*) FROM answers WHERE question_id = :question_id AND option_id = :option_id"""

    options: List[OptionStatistics] = []
    total_answers: int = 0

    for option in question.options:
        values = {
            "question_id": question_id,
            "option_id": option.option_id
        }

        count: int = await database.fetch_val(query=query,values=values)

        options.append(OptionStatistics(option_id=option.option_id,option_text=option.option_text,answers_count=count))

        total_answers += count

    return QuestionStatistics(question_id=question_id,title=question.title,options=options,total_answers=total_answers)

async def get_all_questions_statistics() -> List[QuestionStatistics]:
    query: str = f"""SELECT question_id FROM {TABLE_NAME} ORDER BY question_id"""

    records = await database.fetch_all(query=query)

    statistics: List[QuestionStatistics] = []

    for record in records:
        question_statistics: Optional[QuestionStatistics] = await get_question_statistics(record["question_id"])

        if question_statistics is not None:
            statistics.append(question_statistics)

    return statistics