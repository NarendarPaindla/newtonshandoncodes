from fastapi import FastAPI,Request,Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
templates=Jinja2Templates(directory="templates")
app=FastAPI()
@app.get("/")
def gangadhar(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        
    )

@app.post("/register")
def register_student(name: str=Form(...),email:str=Form(...)):
    return RedirectResponse(
        url="/success",
        status_code=303
    )

@app.get("/success")
def success():

    return {
        "message":"Registration Successful"
    }