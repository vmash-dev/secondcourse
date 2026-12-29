import os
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

pubsub = r.pubsub()
pubsub.subscribe(CHANNEL)

print(f"Subscriber uzhe started and listening to {CHANNEL}")

try:
    for message in pubsub.listen():
        if message["type"] == "message":
            print(message["data"])
except KeyboardInterrupt:
    print("\nSubscriber stopped")
finally:
    pubsub.unsubscribe(CHANNEL)
    pubsub.close()
