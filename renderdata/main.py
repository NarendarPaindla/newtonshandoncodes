from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templatess")

@app.get("/")
def home(request: Request):

    students = [
        {"id": 1, "name": "Ravi"},
        {"id": 2, "name": "Rahul"},
        {"id": 3, "name": "Priya"}
    ]

    return templates.TemplateResponse(
        request=request,
        name="students.html",
        context={
            "students": students
        }
    )