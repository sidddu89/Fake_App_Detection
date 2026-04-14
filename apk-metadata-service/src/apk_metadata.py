"""
APK Metadata Extractor

This module performs SAFE STATIC ANALYSIS ONLY on APK files.
It extracts metadata without executing the APK or any dynamic analysis.

IMPORTANT SECURITY NOTES:
- Static analysis reads the APK file structure without executing it
- APK is NEVER executed or installed
- No runtime behavior is inspected
- This is completely safe as it only reads the file manifest and structure
"""

import os
import tempfile
from typing import Dict, List, Any
from androguard.core.apk import APK



def extract_apk_metadata(apk_path: str) -> Dict[str, Any]:
    """
    Extract metadata from an APK file using static analysis only.
    
    Args:
        apk_path: Path to the APK file
        
    Returns:
        Dictionary containing extracted metadata
        
    Raises:
        Exception: If APK file is invalid or cannot be parsed
    """
    try:
        # Initialize APK object for static analysis
        # This ONLY reads the file structure, never executes it
        apk = APK(apk_path)
        
        # Extract basic app information
        app_name = apk.get_app_name() or "Unknown"
        package_name = apk.get_package() or "Unknown"
        
        # Extract permissions as a list
        permissions = apk.get_permissions() or []
        
        # Extract activities as a list
        activities = []
        for activity in apk.get_activities():
            if activity:
                activities.append(activity)
        
        # Extract SDK versions
        min_sdk = str(apk.get_min_sdk_version() or "Unknown")
        target_sdk = str(apk.get_target_sdk_version() or "Unknown")
        
        # Extract version information
        version_name = apk.get_androidversion_name() or "Unknown"
        version_code = str(apk.get_androidversion_code() or "Unknown")
        
        # Return structured metadata
        metadata = {
            "app_name": app_name,
            "package_name": package_name,
            "permissions": permissions,
            "activities": activities,
            "min_sdk": min_sdk,
            "target_sdk": target_sdk,
            "version_name": version_name,
            "version_code": version_code
        }
        
        return metadata
        
    except Exception as e:
        raise Exception(f"Failed to extract APK metadata: {str(e)}")


def is_valid_apk(file_path: str) -> bool:
    """
    Validate if the file is a valid APK.
    
    Args:
        file_path: Path to the file to validate
        
    Returns:
        True if valid APK, False otherwise
    """
    try:
        # Try to load APK - this will fail if not a valid APK
        APK(file_path)
        return True
    except Exception:
        return False


def safe_cleanup_file(file_path: str) -> None:
    """
    Safely delete a temporary file.
    
    Args:
        file_path: Path to file to delete
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        print(f"Warning: Could not delete temporary file {file_path}: {str(e)}")
