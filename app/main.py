from app.api.routes import documents, auth
from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from app.core.database import TORTOISE_ORM

app = FastAPI(
	title="Infera",
	description="A simple API for document analysis",
	version="0.1.3",
	terms_of_service="https://github.com/JordanNdjock/infera-project",
	contact={
		"name": "Jordan Ndjock",
		"url": "https://github.com/JordanNdjock",
		"email": "clothairegastalia@gmail.com",
	},
)
app.include_router(auth.router)
app.include_router(documents.router)


register_tortoise(
    app,
    config=TORTOISE_ORM,
    generate_schemas=True,
    add_exception_handlers=True
)
