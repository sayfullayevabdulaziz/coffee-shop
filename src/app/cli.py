"""CLI commands for the application."""
import uvicorn

from src.app.main import app


def run_server() -> None:
    """Run the uvicorn server with specified configuration."""
    uvicorn.run(
        app,
        host='0.0.0.0',
        port=8000,
        reload=False,
        access_log=False,
        log_config={
            'version': 1,
            'disable_existing_loggers': False,
        },
    )


if __name__ == '__main__':
    run_server()
