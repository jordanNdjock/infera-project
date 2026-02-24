from tortoise import fields
from app.models.base import BaseModel

class Document(BaseModel):
    filename = fields.CharField(max_length=255)
    file_type = fields.CharField(max_length=100)
    status = fields.CharField(
        max_length=20,
        default="uploaded",
        description="Status of the document (uploaded, processing, completed, failed)"
    )
    analysis_results = fields.JSONField(null=True)

    class Meta:
        table = "documents"
