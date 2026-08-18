from fastapi import FastAPI

from app.routers.home import router as home_router
from app.routers.health import router as health_router
from app.routers.auth import router as auth_router
from app.routers.profile import router as profile_router

app = FastAPI()

app.include_router(home_router)
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(profile_router)