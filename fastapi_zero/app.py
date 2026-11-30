from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from fastapi_zero.schemas import Message

app = FastAPI()


# response_class=HTMLResponse
@app.get("/", status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {"message": "Olá mundo!"}


@app.get("/hello", status_code=HTTPStatus.OK, response_class=HTMLResponse)
def hello_world():
    return """<h1>Hello World</h1>"""
