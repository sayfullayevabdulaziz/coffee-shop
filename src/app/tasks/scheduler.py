from datetime import UTC, datetime, timedelta

import structlog
from sqlalchemy.ext.asyncio import AsyncSession
from taskiq import TaskiqDepends

from src.app.core.db import async_get_db
from src.app.core.taskiq_broker import broker
from src.app.crud.user import crud_user

logger = structlog.get_logger()


@broker.task(schedule=[{"cron": "0 2 * * *", "cron_offset": "Asia/Tashkent"}])
async def delete_unverified_users(db: AsyncSession = TaskiqDepends(async_get_db)):
    """
    Delete unverified users that were created more than 2 days ago.
    This task runs daily at 2:00 AM (Asia/Tashkent timezone) during off-peak hours.
    """
    logger.info("Delete unverified users task executed")

    # Calculate the cutoff date (2 days ago)
    cutoff_date = datetime.now(UTC) - timedelta(days=2)

    try:
        await crud_user.db_delete(
            db=db,
            allow_multiple=True,
            is_verified=False,
            created_at__lt=cutoff_date,
            commit=False,
        )
        await db.commit()
    except Exception as e:
        logger.error("Failed to delete unverified users", error=str(e))
        await db.rollback()
