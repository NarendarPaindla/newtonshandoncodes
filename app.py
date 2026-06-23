from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(
    directory="templates"
)

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "name":"Ravi",
            "age":21,
            "course":"Python"
        }
    )

@app.get("/students")
def students(request: Request):

    data = [
        "Ravi",
        "Kiran",
        "Rahul"
    ]

    return templates.TemplateResponse(
        request=request,
        name="students.html",
        context={
            "students":data
        }
    )