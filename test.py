from redis_client import redis

redis.set("test", "hello")

print(redis.get("test"))