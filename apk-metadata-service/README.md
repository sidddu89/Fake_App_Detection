# APK Metadata Service

**A secure backend service for extracting metadata from APK files using static analysis only.**

---

## 🎯 Purpose

This service provides a safe way to extract metadata from Android APK files without executing them or performing any dynamic analysis. It's designed to be consumed by other backend services that need APK metadata for further processing.

## ⚠️ Important Security Notice

### ✅ What This Service DOES:
- **Static Analysis Only**: Reads APK file structure without execution
- **Metadata Extraction**: Extracts app information from the manifest
- **Safe Processing**: APK files are never installed or run
- **Temporary Storage**: Files are immediately deleted after processing

### ❌ What This Service Does NOT:
- **No LLM/ML**: No artificial intelligence or machine learning
- **No Verdicts**: Does not classify or judge apps
- **No Execution**: APK files are NEVER executed or installed
- **No Dynamic Analysis**: No runtime behavior inspection
- **No Network Calls**: No external API calls

---

## 🔧 Technology Stack

- **Python**: Core programming language
- **FastAPI**: Modern web framework for APIs
- **Androguard**: Static analysis library for APK files
- **Uvicorn**: ASGI server for FastAPI

---

## 📁 Project Structure

```
apk-metadata-service/
│
├── src/
│   ├── __init__.py              # Package initialization
│   └── apk_metadata.py          # Core metadata extraction logic
│
├── main.py                      # FastAPI application entry point
├── requirements.txt             # Python dependencies
└── README.md                    # This documentation
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project**
2. **Navigate to the project directory**:
   ```bash
   cd apk-metadata-service
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Service

```bash
python main.py
```

The service will start at: **http://localhost:8000**

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 📡 API Endpoints

### POST /apk/metadata

Extract metadata from an uploaded APK file.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Field Name: `apk_file`
- File Type: .apk files only

**Example Request (cURL):**
```bash
curl -X POST "http://localhost:8000/apk/metadata" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "apk_file=@example.apk"
```

**Response:**
```json
{
  "success": true,
  "filename": "example.apk",
  "metadata": {
    "app_name": "Example App",
    "package_name": "com.example.app",
    "permissions": [
      "android.permission.INTERNET",
      "android.permission.CAMERA"
    ],
    "activities": [
      "com.example.app.MainActivity",
      "com.example.app.SettingsActivity"
    ],
    "min_sdk": "21",
    "target_sdk": "30",
    "version_name": "1.0.0",
    "version_code": "1"
  }
}
```

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "ok"
}
```

---

## 📋 Extracted Metadata

The service extracts the following metadata fields:

| Field | Type | Description |
|-------|------|-------------|
| `app_name` | string | Human-readable app name |
| `package_name` | string | Unique package identifier |
| `permissions` | list | Android permissions requested |
| `activities` | list | App activities/components |
| `min_sdk` | string | Minimum Android SDK version |
| `target_sdk` | string | Target Android SDK version |
| `version_name` | string | Human-readable version |
| `version_code` | string | Numeric version code |

---

## 🔒 Security Features

### Static Analysis Explained

**Static analysis** reads the APK file structure without executing it. This is completely safe because:

1. **No Execution**: The APK is never run or installed
2. **File Reading Only**: Only reads the manifest and resource files
3. **No Runtime**: No code execution or system calls
4. **Isolated Processing**: Files are processed in temporary locations

### Security Measures

- ✅ **Temporary Files**: APK files are saved to temporary storage only
- ✅ **Automatic Cleanup**: Files are deleted immediately after processing
- ✅ **File Validation**: Validates APK format before processing
- ✅ **Error Handling**: Graceful handling of malformed files
- ✅ **No Network**: No external API calls or network access

---

## 🛠️ How to Use This Service

### For Backend Developers

This service is designed to be consumed by other backend services:

```python
import requests

# Upload APK and get metadata
with open('app.apk', 'rb') as f:
    files = {'apk_file': f}
    response = requests.post(
        'http://localhost:8000/apk/metadata',
        files=files
    )
    
if response.status_code == 200:
    metadata = response.json()['metadata']
    print(f"App Name: {metadata['app_name']}")
    print(f"Package: {metadata['package_name']}")
    print(f"Permissions: {len(metadata['permissions'])}")
```

### Integration Examples

**Security Analysis Service:**
```python
# Get metadata before security analysis
metadata = get_apk_metadata('app.apk')
if 'dangerous_permission' in metadata['permissions']:
    flag_for_review(metadata)
```

**App Store Service:**
```python
# Extract metadata for app listing
metadata = get_apk_metadata('app.apk')
create_app_listing(
    name=metadata['app_name'],
    package=metadata['package_name'],
    version=metadata['version_name']
)
```

---

## 🧪 Testing

### Test with Sample APK

1. **Start the service**: `python main.py`
2. **Upload an APK file** via the API documentation at http://localhost:8000/docs
3. **Check the response** for extracted metadata

### Health Check

```bash
curl http://localhost:8000/health
```

Expected response: `{"status": "ok"}`

---

## 🔧 Development

### Adding New Metadata Fields

To extract additional metadata, modify `src/apk_metadata.py`:

```python
# Add new fields to extract_apk_metadata function
metadata = {
    # ... existing fields ...
    "new_field": apk.get_new_attribute()
}
```

### Error Handling

The service handles:
- Invalid file types
- Corrupted APK files
- Network errors
- File system errors

---

## 📝 Requirements

### Python Dependencies

```
fastapi>=0.68.0
uvicorn>=0.15.0
androguard>=3.3.5
python-multipart>=0.0.5
```

### System Requirements

- **Python**: 3.8 or higher
- **Memory**: 512MB minimum
- **Disk**: Temporary space for uploaded files
- **Network**: Port 8000 available

---

## 🚨 Troubleshooting

### Common Issues

**"Invalid APK file" Error:**
- Ensure the file is a valid Android APK
- Check if the file is corrupted
- Verify the file extension is `.apk`

**"Failed to extract metadata" Error:**
- Check if the APK is properly formatted
- Ensure sufficient disk space for temporary files
- Verify file permissions

**Service won't start:**
- Check if port 8000 is available
- Ensure all dependencies are installed
- Verify Python version compatibility

### Debug Mode

Run with debug logging:
```bash
uvicorn main:app --reload --log-level debug
```

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

When contributing to this service:

1. **Maintain Security**: Never add APK execution or dynamic analysis
2. **Static Analysis Only**: Only read file structures, never execute code
3. **Test Thoroughly**: Ensure all changes maintain security guarantees
4. **Document Changes**: Update documentation for any new features

---

## 📞 Support

For issues or questions:
- Check the troubleshooting section above
- Review the API documentation at `/docs`
- Ensure all security requirements are understood

---

**⚠️ IMPORTANT**: This service is designed for STATIC ANALYSIS ONLY. Never modify it to execute APK files or perform dynamic analysis, as this would compromise security.
