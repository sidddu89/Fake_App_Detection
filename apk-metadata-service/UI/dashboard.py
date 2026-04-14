"""
APK Metadata Dashboard

Streamlit UI for uploading APK files and displaying metadata from the backend service.
This frontend only handles UI - all APK analysis is done by the backend service.
"""

import streamlit as st
import requests
import json
from typing import Dict, Any, List
import time

# Backend service configuration
BACKEND_URL = "http://localhost:8000"

# Sensitive permissions that should be highlighted
SENSITIVE_PERMISSIONS = {
    "android.permission.MANAGE_EXTERNAL_STORAGE": {
        "risk": "HIGH",
        "description": "Can access and modify all files on device"
    },
    "android.permission.QUERY_ALL_PACKAGES": {
        "risk": "HIGH", 
        "description": "Can see all installed apps on device"
    },
    "android.permission.REQUEST_INSTALL_PACKAGES": {
        "risk": "HIGH",
        "description": "Can install other apps without user interaction"
    }
}

def main():
    """Main application entry point."""
    st.set_page_config(
        page_title="APK Metadata Service",
        page_icon="📱",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
        .main-header {
            font-size: 2.5rem;
            color: #1f77b4;
            text-align: center;
            margin-bottom: 2rem;
        }
        .metadata-card {
            background-color: #f0f2f6;
            padding: 1.5rem;
            border-radius: 10px;
            margin: 1rem 0;
        }
        .permission-high {
            background-color: #ffebee;
            border-left: 4px solid #f44336;
            padding: 0.5rem;
            margin: 0.25rem 0;
        }
        .permission-normal {
            background-color: #e8f5e8;
            border-left: 4px solid #4caf50;
            padding: 0.5rem;
            margin: 0.25rem 0;
        }
        .success-message {
            background-color: #e8f5e8;
            padding: 1rem;
            border-radius: 5px;
            border-left: 4px solid #4caf50;
        }
        .error-message {
            background-color: #ffebee;
            padding: 1rem;
            border-radius: 5px;
            border-left: 4px solid #f44336;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown("## 📱 APK Metadata Service")
    st.sidebar.markdown("---")
    
    page = st.sidebar.selectbox(
        "Navigate to:",
        ["🔍 APK Scanner", "📊 History", "📈 Analytics"]
    )
    
    # Display selected page
    if page == "🔍 APK Scanner":
        show_apk_scanner()
    elif page == "📊 History":
        show_history()
    elif page == "📈 Analytics":
        show_analytics()

def show_apk_scanner():
    """Main APK scanning page."""
    st.markdown('<h1 class="main-header">🔍 APK Metadata Scanner</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    Upload an APK file to extract its metadata using safe static analysis.
    The APK file is never executed - only metadata is extracted.
    """)
    
    # File upload section
    st.markdown("### 📁 Upload APK File")
    
    uploaded_file = st.file_uploader(
        "Choose an APK file",
        type=['apk'],
        help="Select an Android APK file for metadata extraction"
    )
    
    if uploaded_file is not None:
        # Display file info
        st.markdown(f"**Selected file:** {uploaded_file.name}")
        st.markdown(f"**File size:** {uploaded_file.size / 1024 / 1024:.2f} MB")
        
        # Analyze button
        if st.button("🚀 Analyze APK", type="primary"):
            analyze_apk_file(uploaded_file)
    else:
        st.info("👆 Upload an APK file to begin analysis")

def analyze_apk_file(uploaded_file):
    """Send APK file to backend for analysis."""
    
    # Show loading spinner
    with st.spinner("🔄 Analyzing APK file..."):
        try:
            # Prepare file for upload
            files = {'apk_file': (uploaded_file.name, uploaded_file, 'application/vnd.android.package-archive')}
            
            # Send request to backend
            response = requests.post(
                f"{BACKEND_URL}/apk/metadata",
                files=files,
                timeout=30
            )
            
            # Hide spinner
            time.sleep(0.5)
            
            if response.status_code == 200:
                # Success - display results
                result = response.json()
                display_metadata_results(result)
            else:
                # Error occurred
                error_msg = "Unknown error"
                try:
                    error_data = response.json()
                    error_msg = error_data.get('detail', 'Unknown error')
                except:
                    error_msg = f"HTTP {response.status_code}: {response.text}"
                
                st.markdown(f'<div class="error-message">❌ Error: {error_msg}</div>', 
                          unsafe_allow_html=True)
                
        except requests.exceptions.ConnectionError:
            st.markdown('<div class="error-message">❌ Cannot connect to backend service. Make sure the service is running at http://localhost:8000</div>', 
                      unsafe_allow_html=True)
        except requests.exceptions.Timeout:
            st.markdown('<div class="error-message">❌ Request timed out. The APK file might be too large or the server is busy.</div>', 
                      unsafe_allow_html=True)
        except Exception as e:
            st.markdown(f'<div class="error-message">❌ Unexpected error: {str(e)}</div>', 
                      unsafe_allow_html=True)

def display_metadata_results(result: Dict[str, Any]):
    """Display the extracted metadata in a clean layout."""
    
    st.markdown('<div class="success-message">✅ Analysis completed successfully!</div>', 
              unsafe_allow_html=True)
    
    metadata = result.get('metadata', {})
    
    # Basic information section
    st.markdown("### 📋 Basic Information")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="metadata-card">', unsafe_allow_html=True)
        st.markdown("**App Name:**")
        st.markdown(f"📱 {metadata.get('app_name', 'Unknown')}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="metadata-card">', unsafe_allow_html=True)
        st.markdown("**Package Name:**")
        st.markdown(f"📦 `{metadata.get('package_name', 'Unknown')}`")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metadata-card">', unsafe_allow_html=True)
        st.markdown("**Version:**")
        st.markdown(f"🏷️ {metadata.get('version_name', 'Unknown')} ({metadata.get('version_code', 'Unknown')})")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="metadata-card">', unsafe_allow_html=True)
        st.markdown("**Android SDK:**")
        st.markdown(f"🤖 Min: {metadata.get('min_sdk', 'Unknown')} | Target: {metadata.get('target_sdk', 'Unknown')}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Permissions section
    st.markdown("### 🔐 Permissions Analysis")
    permissions = metadata.get('permissions', [])
    
    if permissions:
        # Separate sensitive and normal permissions
        sensitive_perms = []
        normal_perms = []
        
        for perm in permissions:
            if perm in SENSITIVE_PERMISSIONS:
                sensitive_perms.append(perm)
            else:
                normal_perms.append(perm)
        
        # Show sensitive permissions first
        if sensitive_perms:
            st.markdown("#### ⚠️ Sensitive Permissions")
            for perm in sensitive_perms:
                risk_info = SENSITIVE_PERMISSIONS[perm]
                st.markdown(f'''
                <div class="permission-high">
                    <strong>{perm}</strong><br>
                    <small>Risk: {risk_info['risk']} - {risk_info['description']}</small>
                </div>
                ''', unsafe_allow_html=True)
        
        # Show normal permissions
        if normal_perms:
            st.markdown("#### ✅ Normal Permissions")
            with st.expander(f"View {len(normal_perms)} normal permissions"):
                for perm in normal_perms:
                    st.markdown(f'''
                    <div class="permission-normal">
                        <strong>{perm}</strong>
                    </div>
                    ''', unsafe_allow_html=True)
        
        # Permission summary
        st.markdown("#### 📊 Permission Summary")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Permissions", len(permissions))
        with col2:
            st.metric("Sensitive", len(sensitive_perms), delta=None, delta_color="inverse")
        with col3:
            st.metric("Normal", len(normal_perms))
    
    else:
        st.info("🔒 No permissions found in this APK")
    
    # Activities section
    st.markdown("### 🎯 Activities")
    activities = metadata.get('activities', [])
    
    if activities:
        with st.expander(f"View {len(activities)} activities"):
            for activity in activities:
                st.code(activity)
        
        st.metric("Total Activities", len(activities))
    else:
        st.info("🎯 No activities found in this APK")
    
    # Raw data section (for developers)
    with st.expander("🔍 View Raw JSON Data"):
        st.json(result)

def show_history():
    """Placeholder history page."""
    st.markdown('<h1 class="main-header">📊 Scan History</h1>', unsafe_allow_html=True)
    st.info("📝 History feature coming soon! This will show previous APK scans.")
    
    # Placeholder content
    st.markdown("### Planned Features:")
    st.markdown("- 📈 Scan history timeline")
    st.markdown("- 🔍 Search and filter scans")
    st.markdown("- 📊 Permission trends")
    st.markdown("- 💾 Export scan results")

def show_analytics():
    """Placeholder analytics page."""
    st.markdown('<h1 class="main-header">📈 Analytics Dashboard</h1>', unsafe_allow_html=True)
    st.info("📊 Analytics feature coming soon! This will show insights from scanned APKs.")
    
    # Placeholder content
    st.markdown("### Planned Analytics:")
    st.markdown("- 📊 Most common permissions")
    st.markdown("- 📈 Permission risk trends")
    st.markdown("- 🏷️ App category analysis")
    st.markdown("- 📱 SDK version distribution")
    st.markdown("- ⚠️ Risk assessment reports")

def check_backend_health():
    """Check if backend service is running."""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

# Run the application
if __name__ == "__main__":
    # Check backend connection
    if not check_backend_health():
        st.sidebar.error("⚠️ Backend service not running!")
        st.sidebar.markdown("Start the backend with:")
        st.sidebar.code("python main.py")
    else:
        st.sidebar.success("✅ Backend connected")
    
    main()