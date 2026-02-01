
import os
import sys
import json
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# Constants
SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly"
]

def load_config():
    # Helper to find and load config.json
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(current_dir, "../../../"))
    config_path = os.path.join(project_root, "config.json")
    
    if not os.path.exists(config_path):
        if os.path.exists("config.json"):
             return json.load(open("config.json", encoding='utf-8'))
        print(f"Error: Config file not found at {config_path}")
        return None
        
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_service_account_path():
    config = load_config()
    if not config or "credentials_path" not in config:
        print("Error: 'credentials_path' not set in config.json")
        return None
        
    creds_path = config["credentials_path"]
    
    if not os.path.isabs(creds_path):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(os.path.join(current_dir, "../../../"))
        
        candidate = os.path.join(project_root, creds_path)
        if os.path.exists(candidate):
            return candidate
            
        if os.path.exists(creds_path):
            return creds_path
            
    return creds_path

def extract_folder_id(folder_url):
    # Support: https://drive.google.com/drive/folders/1mloQIpYp7I8_5bvGzuJlsHnCPMxZiRZm?usp=sharing
    try:
        if "folders/" in folder_url:
            return folder_url.split("folders/")[1].split("?")[0]
        return folder_url # Assume it is already an ID
    except:
        return folder_url

def list_drive_files(folder_url):
    creds_path = get_service_account_path()
    if not creds_path:
        print("Error: service_account.json not found.")
        sys.exit(1)

    creds = Credentials.from_service_account_file(creds_path, scopes=SCOPES)
    service = build('drive', 'v3', credentials=creds)

    folder_id = extract_folder_id(folder_url)
    
    try:
        # Query: inside folder, not trashed, is image or video
        query = f"'{folder_id}' in parents and trashed = false and (mimeType contains 'image/' or mimeType contains 'video/')"
        results = service.files().list(
            q=query,
            pageSize=10, 
            fields="nextPageToken, files(id, name, webViewLink, webContentLink)"
        ).execute()
        
        items = results.get('files', [])
        
        if not items:
            print("No files found.")
            return

        print("Index | Name | Link")
        print("---|---|---")
        for idx, item in enumerate(items):
            # We output a formatted line that the LLM can parse easily.
            # Using webViewLink (viewable in browser).
            print(f"{idx+1} | {item['name']} | {item['webViewLink']}")

    except Exception as e:
        print(f"Error accessing Drive: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python google_drive_client.py <folder_url>")
        sys.exit(1)
        
    list_drive_files(sys.argv[1])
