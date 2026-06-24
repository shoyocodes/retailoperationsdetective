from fastapi import FastAPI

from app.database.base import Base
from app.database.connection import engine

from app.models.user import User
from app.models.investigation import Investigation
from app.routes.investigation import router as investigation_router


from app.routes.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Retail Operations Detective"
)

app.include_router(auth_router)
app.include_router(investigation_router)


@app.get("/")
def root():
    return {
        "message": "API Running Successfully"
    }