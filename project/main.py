from fastapi import FastAPI

from core.database import engine, Base
from accounts.routers.users import router

Base.metadata.create_all(bind=engine)
app = FastAPI()



@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

app.include_router(router)
