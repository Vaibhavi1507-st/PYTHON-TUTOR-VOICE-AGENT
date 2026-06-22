from redis_client import redis

def save_message(room_id, role, text):
    redis.rpush(
        f"transcript:{room_id}",
        f"{role}: {text}"
    )

def get_transcript(room_id):
    return redis.lrange(
        f"transcript:{room_id}",
        0,
        -1
    )