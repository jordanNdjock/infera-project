from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "aerich" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSONB NOT NULL
);
CREATE TABLE IF NOT EXISTS "documents" (
    "id" UUID NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "filename" VARCHAR(255) NOT NULL,
    "file_type" VARCHAR(50) NOT NULL,
    "status" VARCHAR(20) NOT NULL DEFAULT 'uploaded'
);
COMMENT ON COLUMN "documents"."status" IS 'Status of the document (uploaded, processing, completed, failed)';
CREATE TABLE IF NOT EXISTS "users" (
    "id" UUID NOT NULL PRIMARY KEY,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "username" VARCHAR(255) NOT NULL,
    "email" VARCHAR(255) NOT NULL UNIQUE,
    "password" VARCHAR(255) NOT NULL,
    "is_admin" BOOL NOT NULL DEFAULT False
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztmWtv2jAUhv9KlE9UYlWbQldN0yQoTGUqMLWwTa2qyMQORE3sNHbWoqr/fT5OQi5cRq"
    "qywsSXCs4lOefxsf2qPOsew8Tlhw0SONZE/6Q96xR5RH4oeKqajnw/tYNBoJGrQlEaM+Ii"
    "QJaQVhu5nEgTJtwKHF84jEorDV0XjMySgQ4dp6aQOg8hMQUbEzEhgXTc3kmzQzF5Ijz56t"
    "+btkNcnCvVwfBuZTfF1Fe2DhVfVSC8bWRazA09mgb7UzFhdBbtUAHWMaEkQILA40UQQvlQ"
    "Xdxn0lFUaRoSlZjJwcRGoSsy7a7JwGIU+MlquGpwDG/5YBzXPtbOTk5rZzJEVTKzfHyJ2k"
    "t7jxIVgd5Af1F+JFAUoTCm3H6TgENJc/DOJyhYTC+TUkAoCy8iTICtYpgYUojp4LwRRQ89"
    "mS6hYwEDbtTrK5j9aFydXzSuKjLqALphcpijGe/FLiPyAdgUJGyNEhDj8N0EeHx0tAZAGb"
    "UUoPLlAco3ChLtwTzEb9f93mKImZQCyCGVDd5ixxJVzXW4uNtOrCsoQtdQtMf5g5uFV+k2"
    "fhW5nl/2m4oC42IcqKeoBzQlYzgy7fvM5gfDCFn3jyjA5pyHGWxZ7LzLM7yiBVE0VqygY+"
    "gvvkRazAo9WKwFF8zMt/KKwXEU365bZjjstEpcM2Ho4EPIec1E/v220T/bIbWAgabeBH9q"
    "X/SNjKiaxpPTg+Lkqe5WXztWQKBtEy3Y7y3pEY5Hluz5XGYBLo5TD5MP27ntddkD7lN3Gq"
    "/gCsaDTrd9PWh0v+fOglZj0AaPoazTgrVyWjgfZg/RfnYGFxp81W76vXZx4WZxgxsdakKh"
    "YCZljybCmWFLrAmY3Cke+viVC5vP3C/suy5sXHy6rrYjb38UcV9X42RzdlPobEQpApYIRE"
    "mWs6TdhFlfRzTWl2vG+pxk5AKJkJfBmGb8O4byZHMZwgTP38L6tapHY7YmpYiWKBytkqRU"
    "NT9gFuFcYq5qFvN8lwgw20gOBFasSg/1OutgLF8HQ63DlsjKIVcKbk5SKvtKORnKiL2U3E"
    "vJveLYCsWxl5L/6cLOSUk4eMtKyWzObqqfjUhJ4kkZUIbjLOFtIG78v9+bR+gjzh9ZsOA2"
    "Xk4xm7OfxlTScHkIeM6CHxOajLkE0SXaJpNWoDmSeZvCWVbrrS9mmv3+Ze4obnYGBYzDbr"
    "N9VTlWdGWQI6IfrNTPNe+qrF/+ACTP+to="
)
