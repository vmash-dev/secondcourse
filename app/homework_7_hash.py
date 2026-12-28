from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

password = "my_secret_password_123"
hashed = pwd_context.hash(password)

print(f"Password: {password}")
print(f"Hash:     {hashed}")
print(f"Valid:    {pwd_context.verify(password, hashed)}")
print(f"Invalid:  {pwd_context.verify('wrong_password', hashed)}")
