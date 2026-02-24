from tortoise import fields
from app.models.base import BaseModel

class User(BaseModel):
    username = fields.CharField(max_length=255)
    email = fields.CharField(max_length=255, unique=True)
    password = fields.CharField(max_length=255)
    is_admin = fields.BooleanField(default=False)

    class Meta:
        table = "users"