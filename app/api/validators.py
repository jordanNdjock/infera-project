import os
from fastapi import HTTPException, status

ALLOWED_EXTENSIONS = {".txt", ".csv", ".json", ".xlsx"}

def validate_file_type(filename: str):
    """
    Validates the file extension against a list of allowed extensions.
    Raises HTTPException 400 if the extension is not allowed.
    """
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        allowed_str = ", ".join([e.replace(".", "") for e in sorted(ALLOWED_EXTENSIONS)])
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File format not allowed. Allowed formats: {allowed_str}."
        )
