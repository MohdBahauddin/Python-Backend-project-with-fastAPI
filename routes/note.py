
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from models.note import Note
from config.db import conn
from schemas.note import noteEntity, notesEntity
from fastapi.templating import Jinja2Templates

note = APIRouter()

# Getting the templates directory
templates = Jinja2Templates(directory="templates")


# Fetching all notes
@note.get(path="/", response_class=HTMLResponse)
async def readItem(request: Request):
    newDocs = []
    docs = conn.notes.notes.find(filter={})

    for doc in docs:
        newDocs.append({
            "id": doc.get("_id"),
            "title": doc.get("title"),
            "desc": doc.get("desc"),
            "important": doc.get("important")
        })

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "newDocs": newDocs
        }
    )


# Creating a new note
@note.post(path="/")
async def createItem(request: Request):
    form = await request.form()
    formDict = dict(form)

    print(formDict)

    formDict["important"] = formDict.get("important") == "on"

    conn.notes.notes.insert_one(document=formDict)

    # Redirect to homepage after inserting the note
    return RedirectResponse(url="/", status_code=303)
