from fastapi import APIRouter, HTTPException
from typing import Optional, List
from model.question import Question
from model.question_statistics import QuestionStatistics
from service import question_service


router = APIRouter(
    prefix="/question",
    tags=["question"]
)


@router.post("/", status_code=201)
async def create_question(question: Question) -> int:
    return await question_service.create_question(question)

@router.get("/statistics", response_model=List[QuestionStatistics],status_code=200)
async def get_all_questions_statistics() -> List[QuestionStatistics]:
    return await question_service.get_all_questions_statistics()

@router.get("/{question_id}", response_model=Question,status_code=200)
async def get_question_by_id(question_id: int) -> Question:
    question: Optional[Question] = await question_service.get_question_by_id(question_id)

    if question is None:
        raise HTTPException(status_code=404,detail="Question not found")

    return question

@router.get("/{question_id}/statistics", response_model=QuestionStatistics,status_code=200)
async def get_question_statistics(question_id: int) -> QuestionStatistics:
    statistics: Optional[QuestionStatistics] = await question_service.get_question_statistics(question_id)

    if statistics is None:
        raise HTTPException(status_code=404,detail="Question not found")

    return statistics

@router.get("/", response_model=List[Question],status_code=200)
async def get_all_questions() -> List[Question]:
    return await question_service.get_all_questions()



@router.put("/{question_id}", response_model=Question,status_code=200)
async def update_question(question_id: int,question: Question) -> Question:
    existing_question: Optional[Question] = await question_service.get_question_by_id(question_id)

    if existing_question is None:
        raise HTTPException(status_code=404,detail="Question not found")

    updated_question: Optional[Question] = await question_service.update_question(question_id,question)

    if updated_question is None:
        raise HTTPException(status_code=409,detail="Cannot update question with existing answers")

    return updated_question



@router.delete("/{question_id}", status_code=200)
async def delete_question_by_id(question_id: int) -> str:
    result: Optional[str] = await question_service.delete_question_by_id(question_id)

    if result is None:
        raise HTTPException(status_code=404,detail="Question not found")

    return result

