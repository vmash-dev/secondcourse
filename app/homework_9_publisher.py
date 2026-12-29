import os
import time
from dotenv import load_dotenv
import redis

load_dotenv()

CHANNEL = "python_channel"

r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    username=os.getenv("REDIS_USERNAME", "default"),
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
)

print("Publisher started sending mnogo messages")

for i in range(10):
    message = f"Privet Redis! Message #{i}"
    r.publish(CHANNEL, message)
    print(f"Sent: {message}")
    time.sleep(0.3)

print("10 messages successfully sent, teper chitaite")
