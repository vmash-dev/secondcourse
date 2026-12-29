import os
import time
import pika
from dotenv import load_dotenv

load_dotenv()

AMQP_URL = os.getenv("CLOUDAMQP_URL")
QUEUE_NAME = "weather"

params = pika.URLParameters(AMQP_URL)
connection = pika.BlockingConnection(params)
channel = connection.channel()

channel.queue_declare(queue=QUEUE_NAME, durable=True)

for i in range(10):
    message = f"Weather update #{i}: Odesa +10C | Student: Ivan Mashchenko"
    channel.basic_publish(
        exchange="",
        routing_key=QUEUE_NAME,
        body=message.encode("utf-8"),
        properties=pika.BasicProperties(delivery_mode=2),
    )
    print(f"Відправлено: {message}")
    time.sleep(0.5)

connection.close()
print("Усі 10 повідомлень успішно відправлено, читайте скільки хочете!")
