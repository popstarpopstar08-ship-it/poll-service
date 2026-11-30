from fastapi import FastAPI
from repository.database import database
from controller.question_controller import router as question_router
from controller.answer_controller import router as answer_router


app = FastAPI()
app.include_router(question_router)
app.include_router(answer_router)

@app.on_event("startup")
async def startup():
    await database.connect()
    print("Database connected")

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()
    print("Database disconnected")
