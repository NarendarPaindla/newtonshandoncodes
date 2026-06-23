from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
app = FastAPI()

templates=Jinja2Templates(directory="temp")

students=["Ravi","Rahul","Priya"]
employeedata=[{
                "name":"Rohit",
                "salary":55000
                },
                {
                "name":"sharma",
                "salary":45000
                },
                {
                "name":"john",
                "salary":89000
                },
                {
                "name":"alice",
                "salary":15000
                },
            ]
@app.get("/")
def home(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "name": "Ravi",
            "age": 12,
            "salary": 52222,
            "students":students,
            "data":{
                "name":"newton",
                "type":"college",
                "address":{
                    "city":"hyderabad",
                    "state":"Tg"
                }
            },
            "employee":employeedata
            
            
        }
    )

@app.get("/about")
def home(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={
            "name": "Ravi",
            "age": 32,
            "salary": 52222
        }
    )

@app.get("/contact")
def home(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={
            "name": "Ravi",
            "age": 32,
            "salary": 52222
        }
    )