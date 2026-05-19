from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from services import service

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# Home Page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# Submit JD
@app.post("/submit-jd", response_class=HTMLResponse)
def submit_jd(request: Request, jd: str = Form(...)):
    result = service.process_jd(jd)
    return templates.TemplateResponse("results.html", {
        "request": request,
        "type": "jd",
        "data": result
    })


# Submit Resumes
@app.post("/submit-resumes", response_class=HTMLResponse)
def submit_resumes(request: Request, resumes: str = Form(...)):
    resume_list = resumes.split("\n")
    result = service.screen_resumes(resume_list)

    return templates.TemplateResponse("results.html", {
        "request": request,
        "type": "resumes",
        "data": result
    })


# Shortlist
@app.get("/shortlist-ui", response_class=HTMLResponse)
def shortlist_ui(request: Request):
    data = service.shortlist(85)
    return templates.TemplateResponse("results.html", {
        "request": request,
        "type": "shortlist",
        "data": data
    })


# Interview
@app.get("/interview-ui", response_class=HTMLResponse)
def interview_ui(request: Request):
    questions = service.generate_interviews()
    return templates.TemplateResponse("results.html", {
        "request": request,
        "type": "interview",
        "data": questions
    })


# Report
@app.get("/report-ui", response_class=HTMLResponse)
def report_ui(request: Request):
    report = service.report()
    return templates.TemplateResponse("results.html", {
        "request": request,
        "type": "report",
        "data": report
    })