from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
import uvicorn

app = FastAPI(
	title="Infera",
	description="A simple API for document analysis",
	version="0.1.0",
	terms_of_service="https://github.com/JordanNdjock/infera-project",
	contact={
		"name": "Jordan Ndjock",
		"url": "https://github.com/JordanNdjock",
		"email": "clothairegastalia@gmail.com",
	},
)

register_tortoise(
	app, db_url="postgres://postgres:postgres@localhost:5432/infera_db",
	modules={"models": ["app.models"]}, 
	generate_schemas=True, 
	add_exception_handlers=True
)
