from fastapi import FastAPI
from app.database import engine, Base
from views.task import router as task_router

app = FastAPI()

app.include_router(task_router)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def on_startup():
    await init_db()

@app.get("/")
def root():
    return {"message": "Hello"}

