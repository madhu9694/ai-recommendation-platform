from app.schemas.user import UserCreate

user = UserCreate(
    name="John",
    email="john@gmail.com",
    password="john12345"
)

print(user)