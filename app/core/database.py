from app.core.config import settings

TORTOISE_ORM = {
    "connections": {
        # Using asyncpg via the URL from settings
        "default": settings.DATABASE_URL
    },
    "apps": {
        "models": {
            # aerich.models is required for migration history
            "models": [
                "aerich.models", 
                "app.models"
            ],
            "default_connection": "default",
        },
    },
}
