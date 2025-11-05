from fastapi import APIRouter

from src.app.api.v1.login import router as login_router
from src.app.api.v1.user import router as user_router

router = APIRouter(prefix="/v1")

router.include_router(login_router)
router.include_router(user_router)