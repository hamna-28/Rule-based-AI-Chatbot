import random
from utils import clean_text, extract_keywords

class IntentHandler:
    def __init__(self):
        self.intents = {
            "greeting": {
                "patterns": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "greetings", "howdy"],
                "responses": [
                    "Hello! How can I help you today? 😊",
                    "Hi there! What brings you here? 🌟",
                    "Hey! Great to see you! 👋",
                    "Greetings! How are you doing? 🤗"
                ]
            },
            "goodbye": {
                "patterns": ["bye", "goodbye", "see you", "later", "exit", "quit", "cya"],
                "responses": [
                    "Goodbye! Have a great day! 🌟",
                    "See you later! Take care! 👋",
                    "Bye! Come back anytime! 😊",
                    "Farewell! It was nice chatting with you! 🚀"
                ]
            },
            "help": {
                "patterns": ["help", "assist", "support", "what can you do", "capabilities", "features"],
                "responses": [
                    "I can help with information about Python, AI, chatbots, and more! I can also have casual conversations. What would you like to know? 🎯",
                    "I'm here to assist! You can ask me about technology, programming, or just chat. What's on your mind? 💡"
                ]
            },
            "small_talk": {
                "patterns": ["how are you", "how do you do", "what's up", "how's it going", "what's new"],
                "responses": [
                    "I'm doing great! Thanks for asking! How are you? 😊",
                    "I'm functioning perfectly! How can I assist you today? 🚀",
                    "All systems operational! What can I do for you? 💡"
                ]
            },
            "name": {
                "patterns": ["your name", "who are you", "what are you", "introduce yourself"],
                "responses": [
                    "I'm a rule-based chatbot created to assist you. You can call me ChatBot! 🤖",
                    "I'm your friendly neighborhood chatbot! I don't have a specific name, but you can call me whatever you like. 🌟"
                ]
            },
            "feeling": {
                "patterns": ["i feel", "i am feeling", "i'm feeling", "feeling", "sad", "happy", "tired"],
                "responses": [
                    "I'm sorry to hear that. Is there anything I can do to help? 🤗",
                    "I understand. Sometimes it helps to talk. Do you want to discuss something specific? 💡",
                    "That's valid. I'm here to listen and assist you however I can. 🌟"
                ]
            }
        }
        
        # Generic fallback responses
        self.fallback_responses = [
            "I'm not sure I understand. Could you rephrase that? 🤔",
            "I don't have information about that. Would you like to know something else? 😊",
            "That's an interesting topic! Unfortunately, I don't know much about it. Can we talk about something else? 💡",
            "I'm still learning! Could you please ask something else? 🚀",
            "Hmm, I'm not sure about that. Want to chat about something I know? 🌟"
        ]
    
    def detect_intent(self, user_input):
        """Detect the intent from user input"""
        user_input = clean_text(user_input)
        
        for intent, data in self.intents.items():
            patterns = data["patterns"]
            if any(pattern in user_input for pattern in patterns):
                return intent
        
        return None
    
    def get_response(self, intent):
        """Get a response for a detected intent"""
        if intent in self.intents:
            responses = self.intents[intent]["responses"]
            return random.choice(responses)
        return None
    
    def get_fallback_response(self):
        """Get a generic fallback response"""
        return random.choice(self.fallback_responses)
    
    def add_intent(self, intent_name, patterns, responses):
        """Add a new intent"""
        self.intents[intent_name] = {
            "patterns": patterns,
            "responses": responses
        }
        return f"Intent added: {intent_name}"
    
    def get_intent_count(self):
        """Get total number of intents"""
        return len(self.intents)