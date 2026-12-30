from redis_client import test_connection

if test_connection():
    print("Redis Cloud Connected Successfully!")
else:
    print("Redis Connection Failed!")