from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from models import User, Education, Project

app = FastAPI()

Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# HOME PAGE
@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):

    users = db.query(User).all()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "users": users
        }
    )


# ADD USER PAGE
@app.get("/add-user")
def add_user_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="add_user.html",
        context={}
    )


# SAVE USER
@app.post("/add-user")
def add_user(
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    db: Session = Depends(get_db)
):

    user = User(
        name=name,
        email=email,
        phone=phone
    )

    db.add(user)
    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# EDIT USER PAGE
@app.get("/edit-user/{user_id}")
def edit_user_page(
    request: Request,
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    return templates.TemplateResponse(
        request=request,
        name="edit_user.html",
        context={
            "user": user
        }
    )


# UPDATE USER
@app.post("/edit-user/{user_id}")
def update_user(
    user_id: int,
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user:
        user.name = name
        user.email = email
        user.phone = phone

        db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# DELETE USER
@app.get("/delete-user/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user:
        db.delete(user)
        db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# ADD EDUCATION PAGE
@app.get("/add-education/{user_id}")
def add_education_page(
    request: Request,
    user_id: int
):

    return templates.TemplateResponse(
        request=request,
        name="add_education.html",
        context={
            "user_id": user_id
        }
    )


# SAVE EDUCATION
@app.post("/add-education/{user_id}")
def add_education(
    user_id: int,
    degree: str = Form(...),
    college: str = Form(...),
    year: str = Form(...),
    db: Session = Depends(get_db)
):

    education = Education(
        degree=degree,
        college=college,
        year=year,
        user_id=user_id
    )

    db.add(education)
    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# ADD PROJECT PAGE
@app.get("/add-project/{user_id}")
def add_project_page(
    request: Request,
    user_id: int
):

    return templates.TemplateResponse(
        request=request,
        name="add_project.html",
        context={
            "user_id": user_id
        }
    )


# SAVE PROJECT
@app.post("/add-project/{user_id}")
def add_project(
    user_id: int,
    project_name: str = Form(...),
    description: str = Form(...),
    db: Session = Depends(get_db)
):

    project = Project(
        project_name=project_name,
        description=description,
        user_id=user_id
    )

    db.add(project)
    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )


# VIEW RESUME
@app.get("/resume/{user_id}")
def view_resume(
    request: Request,
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    education = db.query(Education).filter(
        Education.user_id == user_id
    ).all()

    projects = db.query(Project).filter(
        Project.user_id == user_id
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="resume.html",
        context={
            "user": user,
            "education": education,
            "projects": projects
        }
    )