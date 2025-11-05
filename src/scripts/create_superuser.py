import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.config import settings
from src.app.core.security import get_password_hash
from src.app.crud.user import crud_user
from src.app.models.user import User

logger = structlog.get_logger()


async def create_superuser(session: AsyncSession):
    """Create a superuser with the given credentials."""
    # Check if user already exists
    try:
        email = settings.ADMIN_EMAIL
        first_name = settings.ADMIN_NAME
        password = settings.ADMIN_PASSWORD

        existing_user = await crud_user.exists(session, email=email)
        if existing_user:
            logger.info("User already exists", email=email)
            return existing_user

        # Create new superuser
        hashed_password = get_password_hash(password)
        superuser = User(
            email=email,
            hashed_password=hashed_password,
            first_name=first_name,
            is_active=True,
            is_verified=True,
            is_superuser=True,
        )

        session.add(superuser)
        await session.commit()
        logger.info("Superuser created successfully", email=email)
    except Exception as e:
        logger.error("Error creating superuser", error=e)
        raise e
