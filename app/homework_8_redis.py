import os
from dotenv import load_dotenv
import redis

load_dotenv()

r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT", "16890")),
    username=os.getenv("REDIS_USERNAME", "default"),
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
)

try:
    if r.ping():
        print("Підключено до Redis")
except Exception as e:
    print(f"Помилка підключення: {e}")
    raise SystemExit(1)

r.set("favorite_car", "Запорожец")
print(f"1. Авто збережено: {r.get('favorite_car')}")

r.set("favorite_pet", "Котость", ex=7200)
print(f"2. Улюбленець збережено (TTL: {r.ttl('favorite_pet')} сек): {r.get('favorite_pet')}")

r.delete("shopping_list")
products = ["Сахар", "Нафтизин", "Опилки", "Кастрюля"]
r.rpush("shopping_list", *products)
r.expire("shopping_list", 7 * 24 * 3600)
print(f"3. Список продуктів: {r.lrange('shopping_list', 0, -1)} (TTL: {r.ttl('shopping_list')} сек)")

r.delete("cake_ingredients")
r.hset("cake_ingredients", mapping={"Опилки": "250", "Нафтизин": "500"})
print(f"4. Початкові інгредієнти торта: {r.hgetall('cake_ingredients')}")

r.hset("cake_ingredients", "Сахар", "300")
print(f"5. Додано цукор: {r.hgetall('cake_ingredients')}")

r.hset("cake_ingredients", "Сахар", "500")
print(f"6. Виправлено цукор: {r.hgetall('cake_ingredients')}")
