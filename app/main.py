from fastapi import FastAPI

from app.database import Base, engine

from app.models.user import User

from app.routes.auth import router as auth_router

from app.routes.users import router as users_router

from app.routes import lost_items

from app.routes import found_items, claims, matches, reports

app = FastAPI(
    title="Lost & Found Management System"
)

Base.metadata.create_all(bind=engine)

app.include_router(
    auth_router,
    prefix="/api/v1"
)

app.include_router(
    users_router,
    prefix="/api/v1"
)

app.include_router(
    lost_items.router,
    prefix="/api/v1"
)

app.include_router(
    found_items.router,
    prefix="/api/v1"
)

app.include_router(
    claims.router,
    prefix="/api/v1"
)

app.include_router(
    matches.router,
    prefix="/api/v1"
)

app.include_router(
    reports.router,
    prefix="/api/v1"
)

@app.get("/")
def home():
    return {"message": "Lost & Found Management System"}