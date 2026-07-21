from intent_handler import IntentHandler
from knowledge_base import KnowledgeBase
from conversation_logger import ConversationLogger
from utils import clean_text
import random

class ChatBot:
    def __init__(self, name="ChatBot"):
        self.name = name
        self.intent_handler = IntentHandler()
        self.knowledge_base = KnowledgeBase()
        self.logger = ConversationLogger()
        self.running = True
        
    def process_input(self, user_input):
        """Process user input and generate response"""
        if not user_input or user_input.strip() == "":
            return "Please say something. I'm listening! 👂"
        
        # Check for exit command
        if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
            self.running = False
            return "Goodbye! It was nice chatting with you! 👋 Take care!"
        
        # Clean input
        cleaned_input = clean_text(user_input)
        
        # Log user input
        self.logger.log_conversation(user_input, "Processing...", "unknown")
        
        # Try to detect intent
        intent = self.intent_handler.detect_intent(user_input)
        
        if intent:
            # Get intent-based response
            response = self.intent_handler.get_response(intent)
            if response:
                # Add some variation
                if random.random() < 0.3:
                    follow_ups = [
                        " Would you like to know more?",
                        " Is there anything else I can help with?",
                        " Feel free to ask more questions!",
                        " What else would you like to know?"
                    ]
                    response += random.choice(follow_ups)
                
                self.logger.log_conversation(user_input, response, intent)
                return response
        
        # If no intent detected, try knowledge base
        kb_response = self.knowledge_base.get_response(user_input)
        if kb_response:
            prefixes = [
                "I know about that! ",
                "Here's what I know: ",
                "Great question! ",
                "Let me share what I know: "
            ]
            response = random.choice(prefixes) + kb_response
            self.logger.log_conversation(user_input, response, "knowledge")
            return response
        
        # Check if it's a question
        if any(word in user_input.lower() for word in ['?', 'what', 'why', 'how', 'when', 'where']):
            fallback_responses = [
                "That's a good question! 🤔 I'm still learning about that. Would you like to know about something else?",
                "I wish I knew the answer to that! 😅 Can I help you with something else?",
                "Hmm, I don't have information about that yet. Is there anything specific you'd like to know?",
                "Interesting question! 🤔 I'll add that to my learning list. Meanwhile, can I help you with something else?"
            ]
            response = random.choice(fallback_responses)
            self.logger.log_conversation(user_input, response, "fallback_question")
            return response
        
        # Fallback response with personality
        fallback_responses = [
            "I'm not sure I understand. Could you rephrase that? 🤔",
            "That's interesting! But I'm not quite sure what you mean. Can you elaborate?",
            "I'm still learning! Could you please ask something else? 😊",
            "Hmm, I don't have information about that. Want to chat about something else?",
            "I'm not sure about that, but I'd love to learn! Can you tell me more? 🌟"
        ]
        fallback_response = random.choice(fallback_responses)
        self.logger.log_conversation(user_input, fallback_response, "fallback")
        return fallback_response
    
    def get_history(self, limit=10):
        """Get conversation history"""
        return self.logger.get_history(limit)
    
    def search_history(self, query):
        """Search through conversation history"""
        return self.logger.search_history(query)
    
    def add_knowledge(self, topic, keywords, response):
        """Add knowledge to knowledge base"""
        return self.knowledge_base.add_knowledge(topic, keywords, response)
    
    def add_intent(self, intent_name, patterns, responses):
        """Add a new intent"""
        return self.intent_handler.add_intent(intent_name, patterns, responses)
    
    def show_status(self):
        """Show bot status information"""
        history_count = len(self.logger.history)
        status = f"""
        🤖 Bot Status Report 📊
        {'='*40}
        • Name: {self.name}
        • Status: {'Running' if self.running else 'Stopped'}
        • Intents: {self.intent_handler.get_intent_count()}
        • Knowledge Topics: {self.knowledge_base.get_topic_count()}
        • Conversation Entries: {history_count}
        """
        return status