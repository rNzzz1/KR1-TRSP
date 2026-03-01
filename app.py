from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from models import Feedback, User, UserWithAge

application = FastAPI()
BASE_DIR = Path(__file__).resolve().parent

feedbacks: list[Feedback] = []


@application.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Добро пожаловать в мое FastAPI приложение!"}


@application.get("/page")
def get_html_page() -> FileResponse:
    return FileResponse(BASE_DIR / "index.html")


@application.post("/calculate")
def calculate(num1: float, num2: float) -> dict[str, float]:
    return {"result": num1 + num2}


@application.get("/users", response_model=User)
def get_user() -> User:
    return User(name="Ovsep Uzunyan", id=1)


@application.post("/user")
def create_user(user: UserWithAge) -> dict:
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": user.age >= 18,
    }


@application.post("/feedback")
def create_feedback(feedback: Feedback) -> dict[str, str]:
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
