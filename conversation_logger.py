import json
from datetime import datetime
from utils import get_timestamp

class ConversationLogger:
    def __init__(self, log_file="conversation_history.json"):
        self.log_file = log_file
        self.history = []
        self.load_history()
    
    def load_history(self):
        """Load existing conversation history"""
        try:
            with open(self.log_file, 'r') as f:
                self.history = json.load(f)
        except FileNotFoundError:
            self.history = []
    
    def save_history(self):
        """Save conversation history to file"""
        with open(self.log_file, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def log_conversation(self, user_input, bot_response, intent=None):
        """Log a conversation exchange"""
        entry = {
            "timestamp": get_timestamp(),
            "user": user_input,
            "bot": bot_response,
            "intent": intent
        }
        self.history.append(entry)
        self.save_history()
    
    def get_history(self, limit=None):
        """Get conversation history"""
        if limit:
            return self.history[-limit:]
        return self.history
    
    def clear_history(self):
        """Clear conversation history"""
        self.history = []
        self.save_history()
    
    def export_history(self, file_path):
        """Export history to a different file"""
        with open(file_path, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def search_history(self, query):
        """Search through conversation history"""
        results = []
        for entry in self.history:
            if query.lower() in entry['user'].lower() or query.lower() in entry['bot'].lower():
                results.append(entry)
        return results