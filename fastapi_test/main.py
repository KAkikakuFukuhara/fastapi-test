from typing import Dict

from fastapi import FastAPI
from fastapi_test.routers import task, done

app = FastAPI()

@app.get("/hello")
def hello() -> Dict[str, str]:
    return {"message": "hello world"}


app.include_router(task.router)
app.include_router(done.router)
