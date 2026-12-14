from app.schemas.user import UserCreate

user = UserCreate(
    name="John",
    email="john",
    password="john12345"
)

print(user)