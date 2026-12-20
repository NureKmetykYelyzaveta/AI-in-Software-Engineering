import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app import database, routes


@asynccontextmanager
async def lifespan(application: FastAPI):
    database.initialize(application.state.db_path)
    yield


def create_app(db_path: str | Path = "data/app.db") -> FastAPI:
    application = FastAPI(title="Mini Issue Tracker", lifespan=lifespan)
    application.state.db_path = Path(db_path)
    application.include_router(routes.router)

    @application.exception_handler(sqlite3.Error)
    async def database_error(request: Request, exc: sqlite3.Error):
        return JSONResponse(
            status_code=500,
            content={
                "detail": [
                    {
                        "type": "internal_error",
                        "loc": ["server"],
                        "msg": "Внутрішня помилка сервера.",
                    }
                ]
            },
        )

    return application


app = create_app()
