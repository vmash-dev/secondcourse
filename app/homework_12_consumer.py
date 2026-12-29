import os
import pika
from dotenv import load_dotenv

load_dotenv()

AMQP_URL = os.getenv("CLOUDAMQP_URL")
QUEUE_NAME = "weather"

params = pika.URLParameters(AMQP_URL)
connection = pika.BlockingConnection(params)
channel = connection.channel()

channel.queue_declare(queue=QUEUE_NAME, durable=True)


def callback(ch, method, properties, body):
    print(f"Отримано з черги '{QUEUE_NAME}': {body.decode('utf-8')}")


channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback, auto_ack=True)

print(f"Очікування повідомлень у черзі '{QUEUE_NAME}'. Для зупинки натисни Ctrl+C...")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    print("\nСпоживач зупинено.")
finally:
    connection.close()
