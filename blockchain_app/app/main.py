from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from .blockchain import Blockchain

app=FastAPI(title="Mini Blockchain")
templates=Jinja2Templates(directory="app/templates")
chain=Blockchain()
@app.get("/",response_class=HTMLResponse)
def home(request:Request):
    return templates.TemplateResponse("index.html",{"request":request,"chain":chain.chain})
@app.post("/add",response_class=RedirectResponse)
def add(data:str=Form(...)):
    chain.add_block(data)
    return RedirectResponse("/",status_code=303)
