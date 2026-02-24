import os
import uuid
import logging
from fastapi import APIRouter, UploadFile, File, HTTPException, status, BackgroundTasks
from app.models.document import Document
from app.schemas.document import DocumentResponse
from app.services.file_parser import save_upload_file
from app.services.analyzer import analyze_file
from app.api.deps import get_current_user
from app.api.validators import validate_file_type
from app.models.user import User
from fastapi import Depends

router = APIRouter(prefix="/documents", tags=["documents"])

UPLOAD_DIR = "uploads" # We can use a constant for now
logger = logging.getLogger(__name__)

async def process_document(document_id: uuid.UUID, file_path: str):
    try:
        # Mark as processing
        document = await Document.get(id=document_id)
        document.status = "processing"
        await document.save()
        
        # Run analysis
        results = analyze_file(file_path)
        
        # Save results and mark as completed
        document.analysis_results = results
        document.status = "completed"
        await document.save()
        logger.info(f"Document {document_id} processed successfully")
        
    except Exception as e:
        logger.error(f"Failed to process document {document_id}: {str(e)}")
        # If it fails at any point, mark as failed
        try:
            document = await Document.get(id=document_id)
            document.status = "failed"
            await document.save()
        except Exception as inner_e:
            logger.error(f"Failed to update document status to failed: {str(inner_e)}")

# ... (existing imports and process_document function)

@router.post("/process", status_code=status.HTTP_201_CREATED)
async def process_new_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    """
    Protected route to upload, validate and start processing a document.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")
    
    # Validate file format
    validate_file_type(file.filename)
    
    file_ext = os.path.splitext(file.filename)[1].lower()
    unique_filename = f"{uuid.uuid4()}{file_ext}"
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    destination_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    try:
        await save_upload_file(file, destination_path)
    except Exception as e:
        logger.error(f"Failed to save file: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal error while saving file"
        )
        
    # Create the database entry
    document = await Document.create(
        filename=file.filename,
        file_type=file.content_type or "application/octet-stream",
        status="uploaded"
    )
    
    # Trigger background task
    background_tasks.add_task(process_document, document.id, destination_path)
    
    return {
        "message": "File uploaded and processing started",
        "document_id": str(document.id)
    }

@router.get("/{document_id}/results")
async def get_document_results(
    document_id: uuid.UUID,
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve the standard analysis results for a document.
    """
    document = await Document.get_or_none(id=document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    if document.status != "completed":
        return {
            "status": document.status,
            "message": "Analysis is still in progress or failed",
            "results": None
        }
    
    return document.analysis_results

