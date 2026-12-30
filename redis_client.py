
import os
import redis
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")

redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True,
    socket_connect_timeout=10,
    socket_timeout=10
)


def test_connection():
    try:
        response = redis_client.ping()

        if response:
            print("Redis Cloud connection successful!")
            return True

    except redis.RedisError as error:
        print("Redis connection failed:", error)

    return False


def get_cache(key: str):
    try:
        return redis_client.get(key)
    except redis.RedisError as error:
        print("Redis GET error:", error)
        return None


def set_cache(key: str, value: str, expire: int = 60):
    try:
        redis_client.setex(key, expire, value)
    except redis.RedisError as error:
        print("Redis SET error:", error)


def delete_cache(*keys: str):
    try:
        if keys:
            redis_client.delete(*keys)
    except redis.RedisError as error:
        print("Redis DELETE error:", error)
