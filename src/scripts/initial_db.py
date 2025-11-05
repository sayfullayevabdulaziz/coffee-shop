import asyncio

from src.app.core.db import local_session

from .create_superuser import create_superuser


async def main():
    async with local_session() as session:
        # Create Superuser
        await create_superuser(session)


if __name__ == "__main__":
    asyncio.run(main())
