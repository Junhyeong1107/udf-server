from fastapi import FastAPI
from app.routers import user, owner, location

app = FastAPI()

app.include_router(user.router)
app.include_router(owner.router)
app.include_router(location.router)
