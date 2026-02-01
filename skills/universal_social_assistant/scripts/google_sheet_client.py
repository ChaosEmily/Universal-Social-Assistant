
import os
import json
import gspread
from google.oauth2.service_account import Credentials
import sys

# Constants
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

def load_config():
    # Helper to find and load config.json
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Look up 3 levels: scripts -> universal_social_assistant -> skills -> ProjectRoot
    project_root = os.path.abspath(os.path.join(current_dir, "../../../"))
    config_path = os.path.join(project_root, "config.json")
    
    if not os.path.exists(config_path):
        # Fallback for when running directly in root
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
    
    # Resolve relative path against project root if needed
    # If path starts with ./, it is relative to where we expect the root to be
    if not os.path.isabs(creds_path):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(os.path.join(current_dir, "../../../"))
        
        # Check if looking in root works
        candidate = os.path.join(project_root, creds_path)
        if os.path.exists(candidate):
            return candidate
            
        # Fallback: check CWD
        if os.path.exists(creds_path):
            return creds_path
            
    return creds_path

import argparse

def append_row_to_sheet(sheet_url, data_dict):
    """
    Appends a row to the specified Google Sheet using named columns.
    data_dict should map header names to values.
    """
    creds_path = get_service_account_path()
    if not creds_path:
        print("Error: service_account.json not found.")
        sys.exit(1)

    creds = Credentials.from_service_account_file(creds_path, scopes=SCOPES)
    client = gspread.authorize(creds)

    try:
        sheet = client.open_by_url(sheet_url).sheet1
        
        # 1. Read Headers
        headers = sheet.row_values(1)
        # Expected: ['Row_ID', 'Post_Time', 'Category', 'Pain_Point', 'Topic_Outline', 'Key_Data', 'Is_Approved', 'AI_Content', 'Media_URL', 'Status', 'Threads_URL', 'Error_Log']
        
        # 2. Prepare Row
        new_row = []
        
        # Calculate ID (special handling for Row_ID)
        col_a_values = sheet.col_values(1)
        valid_ids = []
        for val in col_a_values[1:]:
             if val.isdigit():
                 valid_ids.append(int(val))
        next_id = max(valid_ids) + 1 if valid_ids else 1
        
        # 3. Map data to headers
        for col_name in headers:
            if col_name == 'Row_ID':
                new_row.append(next_id)
            else:
                # Get from args, default to empty string
                # Normalize keys to match header (case sensitive? usually headers are fixed)
                val = data_dict.get(col_name, "")
                if isinstance(val, str):
                    val = val.replace('\\n', '\n')
                new_row.append(val)
        
        print(f"Debug: Appending Row ID {next_id}")
        # print(f"Debug: Row Data: {new_row}")
        
        sheet.append_row(new_row)
        print(f"Success: Appended row with ID {next_id}")
        return next_id

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Append a row to Google Sheet.')
    parser.add_argument('--url', required=True, help='Google Sheet URL')
    parser.add_argument('--post_time', help='Post Time')
    parser.add_argument('--category', help='Category')
    parser.add_argument('--pain_point', help='Pain Point')
    parser.add_argument('--topic_outline', help='Topic Outline')
    parser.add_argument('--key_data', help='Key Data')
    parser.add_argument('--is_approved', help='Is Approved')
    parser.add_argument('--ai_content', help='AI Content')
    parser.add_argument('--media_url', help='Media URL')
    parser.add_argument('--status', help='Status')
    
    args = parser.parse_args()
    
    # Map args to Header Names (Exact match required)
    data_map = {
        'Post_Time': args.post_time,
        'Category': args.category,
        'Pain_Point': args.pain_point,
        'Topic_Outline': args.topic_outline,
        'Key_Data': args.key_data,
        'Is_Approved': args.is_approved,
        'AI_Content': args.ai_content,
        'Media_URL': args.media_url,
        'Status': args.status
    }
    
    append_row_to_sheet(args.url, data_map)
