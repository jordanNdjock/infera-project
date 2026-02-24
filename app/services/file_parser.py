import aiofiles
from fastapi import UploadFile
from pathlib import Path

async def save_upload_file(upload_file: UploadFile, destination_path: str | Path) -> str:
    """
    Saves an uploaded file asynchronously to the given destination path.
    
    Args:
        upload_file (UploadFile): The file uploaded via FastAPI.
        destination_path (str | Path): The path where the file should be saved.
        
    Returns:
        str: The final path where the file was saved.
    """
    dest = Path(destination_path)
    
    # Ensure the directory exists
    dest.parent.mkdir(parents=True, exist_ok=True)
    
    # Asynchronous file save in chunks
    async with aiofiles.open(dest, 'wb') as out_file:
        while content := await upload_file.read(1024 * 1024):  # Read in 1MB chunks
            await out_file.write(content)
            
    return str(dest)
