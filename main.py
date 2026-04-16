from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.database import Base, engine
from app.exceptions import TaskNotFoundError
from app.router import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TaskMaster Pro")


@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(request: Request, exc: TaskNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


app.include_router(router)
