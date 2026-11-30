import httpx
from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from model.answer import Answer
from service import answer_service


router = APIRouter(
    prefix="/answer",
    tags=["answer"]
)

@router.post("/", status_code=201)
async def create_answer(answer: Answer) -> int:
    try:
        answer_id: Optional[int] = await answer_service.create_answer(answer)

    except httpx.HTTPError:
        raise HTTPException(status_code=503,detail="Could not verify user with user service. Please retry")

    if answer_id is None:
        raise HTTPException(status_code=400,detail="Cannot submit answer: question or user not found, user not registered, answer already exists, or option is invalid")

    return answer_id

@router.get("/{answer_id}", response_model=Answer,status_code=200)
async def get_answer_by_id(answer_id: int) -> Answer:
    answer: Optional[Answer] = await answer_service.get_answer_by_id(answer_id)

    if answer is None:
        raise HTTPException(status_code=404,detail="Answer not found")

    return answer

@router.get("/user/{user_id}", response_model=List[Answer],status_code=200)
async def get_answers_by_user_id(user_id: int) -> List[Answer]:
    try:
        answers: Optional[List[Answer]] = await answer_service.get_answers_by_user_id(user_id)

    except httpx.HTTPError:
        raise HTTPException(status_code=503,detail="Could not verify user with user service. Please retry")

    if answers is None:
        raise HTTPException(status_code=404,detail="User not found")

    return answers


@router.get("/user/{user_id}/count", status_code=200)
async def get_user_answers_count(user_id: int) -> int:
    try:
        answers_count: Optional[int] = await answer_service.get_user_answers_count(user_id)

    except httpx.HTTPError:
        raise HTTPException(status_code=503,detail="Could not verify user with user service. Please retry")

    if answers_count is None:
        raise HTTPException(status_code=404,detail="User not found")

    return answers_count

@router.put("/{answer_id}", response_model=Answer,status_code=200)
async def update_answer(answer_id: int,user_id: int,option_id: int = Query(gt=0)) -> Answer:
    existing_answer: Optional[Answer] = await answer_service.get_answer_by_id(answer_id)

    if existing_answer is None:
        raise HTTPException(status_code=404,detail="Answer not found")

    try:
        updated_answer: Optional[Answer] = await answer_service.update_answer(answer_id,user_id,option_id)

    except httpx.HTTPError:
        raise HTTPException(status_code=503,detail="Could not verify user with user service. Please retry")

    if updated_answer is None:
        raise HTTPException(status_code=400,detail="Cannot update answer: user not found or not registered, answer belongs to another user, or option is invalid")

    return updated_answer

@router.delete("/{answer_id}", status_code=200)
async def delete_answer_by_id(answer_id: int,user_id: int) -> str:
    existing_answer: Optional[Answer] = await answer_service.get_answer_by_id(answer_id)

    if existing_answer is None:
        raise HTTPException(status_code=404,detail="Answer not found")

    result: Optional[str] = await answer_service.delete_answer_by_id(answer_id,user_id)

    if result is None:
        raise HTTPException(status_code=403, detail="Answer belongs to another user")

    return result


@router.delete("/user/{user_id}", status_code=200)
async def delete_answers_by_user_id(user_id: int) -> str:
    return await answer_service.delete_answers_by_user_id(user_id)