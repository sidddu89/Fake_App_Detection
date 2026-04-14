"""
APK Metadata Service Backend

A FastAPI service that extracts metadata from uploaded APK files.
Performs SAFE STATIC ANALYSIS ONLY - no execution, no AI/ML.

Security Features:
- APK files are never executed
- Only metadata extraction via static analysis
- Temporary files are automatically deleted
- No external network calls
"""

import os
import tempfile
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
import uvicorn

# Add src directory to path for imports
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.apk_metadata import extract_apk_metadata, is_valid_apk, safe_cleanup_file

# Initialize FastAPI app
app = FastAPI(
    title="APK Metadata Service",
    description="Safe static analysis service for extracting APK metadata",
    version="1.0.0"
)


@app.get("/")
async def root():
    """Root endpoint with service information."""
    return {
        "service": "APK Metadata Service",
        "version": "1.0.0",
        "description": "Safe static analysis for APK metadata extraction",
        "endpoints": {
            "health": "/health",
            "extract_metadata": "/apk/metadata"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/apk/metadata")
async def extract_apk_metadata_endpoint(apk_file: UploadFile = File(...)):
    """
    Extract metadata from uploaded APK file.
    
    Args:
        apk_file: Uploaded APK file (multipart/form-data)
        
    Returns:
        JSON response with extracted metadata
        
    Raises:
        HTTPException: If file is invalid or extraction fails
    """
    # Validate file extension
    if not apk_file.filename.lower().endswith('.apk'):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Only .apk files are allowed."
        )
    
    # Create temporary file
    temp_file_path = None
    try:
        # Create temporary file to store uploaded APK
        with tempfile.NamedTemporaryFile(delete=False, suffix='.apk') as temp_file:
            # Write uploaded content to temporary file
            content = await apk_file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        # Validate APK file
        if not is_valid_apk(temp_file_path):
            raise HTTPException(
                status_code=400,
                detail="Invalid APK file. The file could not be parsed."
            )
        
        # Extract metadata using static analysis only
        metadata = extract_apk_metadata(temp_file_path)
        
        # Return successful response with metadata
        return JSONResponse(
            status_code=200,
            content={
                "success": True,
                "filename": apk_file.filename,
                "metadata": metadata
            }
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
        
    except Exception as e:
        # Handle unexpected errors
        raise HTTPException(
            status_code=500,
            detail=f"Failed to extract metadata: {str(e)}"
        )
        
    finally:
        # IMPORTANT: Always clean up temporary file
        if temp_file_path:
            safe_cleanup_file(temp_file_path)


@app.get("/apk/metadata")
async def metadata_endpoint_info():
    """Information about the metadata extraction endpoint."""
    return {
        "endpoint": "/apk/metadata",
        "method": "POST",
        "content_type": "multipart/form-data",
        "field_name": "apk_file",
        "file_types": [".apk"],
        "description": "Extract metadata from APK files using static analysis only",
        "extracted_fields": [
            "app_name",
            "package_name", 
            "permissions",
            "activities",
            "min_sdk",
            "target_sdk",
            "version_name",
            "version_code"
        ],
        "security_note": "APK files are never executed - only static analysis is performed"
    }


if __name__ == "__main__":
    print("🚀 Starting APK Metadata Service")
    print("📡 Service will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔧 Health Check: http://localhost:8000/health")
    print("⚠️  SECURITY: This service performs STATIC ANALYSIS ONLY - APK files are never executed")
    print("\n⏳ Starting server...")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
