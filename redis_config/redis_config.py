import asyncio
from redis.asyncio import Redis
from config.config import settings

redis_client = Redis.from_url(
    settings.REDIS_URL,
    socket_timeout=5,
    health_check_interval=30,
    decode_responses=True
)

async def get_async_redis():
    return redis_client
