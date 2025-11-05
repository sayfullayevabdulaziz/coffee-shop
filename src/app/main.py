from src.app.core.setup import create_app
from src.app.api import router

app = create_app(router)
