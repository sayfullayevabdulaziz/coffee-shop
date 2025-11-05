import taskiq_fastapi
from taskiq import TaskiqScheduler
from taskiq.schedule_sources import LabelScheduleSource
from taskiq_redis import RedisAsyncResultBackend, RedisStreamBroker

from src.app.core.config import settings

# Enhanced broker configuration for better concurrency and reliability
broker = RedisStreamBroker(
    url=settings.REDIS_URL,
    queue_name="coffee_shop_queue",
    # Increase max_connections for better concurrent performance
    max_connection_pool_size=20,
).with_result_backend(
    RedisAsyncResultBackend(
        redis_url=settings.REDIS_URL,
        # Increase max_connections for result backend as well
        max_connection_pool_size=10,
    ),
)

taskiq_fastapi.init(broker, "src.app.main:app")


scheduler = TaskiqScheduler(
    broker=broker,
    sources=[LabelScheduleSource(broker)],
)