import json
from datetime import datetime
from multiprocessing.synchronize import Event
#Lz!i(,2[@Xo$KeG@x3n

from fastapi import FastAPI
from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import Response, JSONResponse, HTMLResponse
from typing import List

from starlette.staticfiles import StaticFiles

app = FastAPI()


@app.get("/")
def read_hello():
    return {"message": "Hello World"}


@app.get("/ping")
def pong():
    return Response("pong", status_code=200)

@app.get("/home")
def home():
    with open("welcome.html", "r", encoding="utf-8") as file:
        html_content = file.read()
    return Response(content=html_content, status_code=200, media_type="text/html")

@app.get("/not_found")
def catch_all(full_path: str):
    with open("not-Found.html", "r", encoding="utf-8") as file:
        html_content = file.read()
        return Response(content=html_content, status_code=404, media_type="text/html")




class object_list(BaseModel):
    author : str
    title : str
    content : str
    creation_datetime : datetime

creation_list : List[object_list] = []

def list():
    creation_store = []
    for creation in creation_store:
        creation_store.append(creation)
    return creation_store



@app.post("/posts")
def list_creation():
    return Response({"Events" : list()}, status_code=201)

