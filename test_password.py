
print("Starting password test...")

from app.services.auth import hash_password, verify_password

print("Authentication module imported successfully!")

password = "john12345"

hashed = hash_password(password)

print("Original password:", password)
print("Hashed password:", hashed)

print("Correct password:", verify_password(password, hashed))
print("Wrong password:", verify_password("wrong123", hashed))

print("Test completed!")
