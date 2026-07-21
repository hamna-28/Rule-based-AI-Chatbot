import re
import json
from datetime import datetime

def clean_text(text):
    """Clean and normalize user input"""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s\?\!\.]', '', text)
    return text

def extract_keywords(text, keyword_list):
    """Extract keywords from text"""
    text = clean_text(text)
    found_keywords = []
    for keyword in keyword_list:
        if keyword in text:
            found_keywords.append(keyword)
    return found_keywords

def get_timestamp():
    """Get current timestamp as string"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def load_json(file_path):
    """Load JSON data from file"""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def save_json(file_path, data):
    """Save data to JSON file"""
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)