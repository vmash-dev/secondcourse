from datetime import datetime, timedelta, timezone
from time import sleep
import jwt

SECRET_KEY = "my-very-strong-local-jwt-secret-key-2026"
ALGORITHM = "HS256"

try:
    from utils_pyjwt import create_jwt, extract_payload_from_jwt
except ImportError:
    def create_jwt(subject: str, payload: dict, lifetime_sec: int) -> str:
        now = datetime.now(timezone.utc)
        claims = {
            **payload,
            "sub": subject,
            "iat": now,
            "exp": now + timedelta(seconds=lifetime_sec),
        }
        return jwt.encode(claims, SECRET_KEY, algorithm=ALGORITHM)


    def extract_payload_from_jwt(token: str) -> dict:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

payload = {"surname": "Zuzya", "group": "4-V", "sub": "1488"}

token = create_jwt(subject=payload["sub"], payload=dict(payload), lifetime_sec=3)

print("TOKEN:", token)
print("-" * 50)

try:
    data = extract_payload_from_jwt(token)
    print("Успішно декодовано:", data)
except jwt.PyJWTError as e:
    print("Помилка:", e)

sleep(4)
try:
    extract_payload_from_jwt(token)
except jwt.ExpiredSignatureError as e:
    print("Помилка (прострочено):", e)
except jwt.PyJWTError as e:
    print("Інша помилка JWT:", e)

fresh_token = create_jwt(subject=payload["sub"], payload=dict(payload), lifetime_sec=60)
wrong_secret = "wrong_key_123"
try:
    jwt.decode(jwt=fresh_token, key=wrong_secret, algorithms=[ALGORITHM])
except jwt.InvalidSignatureError as e:
    print("Помилка (невірний підпис):", e)
except jwt.PyJWTError as e:
    print("Інша помилка JWT:", e)
