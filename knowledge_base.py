import json
from utils import extract_keywords

class KnowledgeBase:
    def __init__(self):
        self.knowledge = {
            "python": {
                "keywords": ["python", "programming", "code", "language", "script"],
                "response": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's widely used in data science, web development, automation, and more."
            },
            "ai": {
                "keywords": ["ai", "artificial intelligence", "machine learning", "ml", "deep learning"],
                "response": "Artificial Intelligence (AI) refers to the simulation of human intelligence in machines. It includes subfields like machine learning, deep learning, natural language processing, and computer vision."
            },
            "chatbot": {
                "keywords": ["chatbot", "bot", "conversational", "assistant"],
                "response": "A chatbot is a software application that conducts conversations via text or text-to-speech. I'm a rule-based chatbot that uses pattern matching to understand and respond to user inputs."
            },
            "weather": {
                "keywords": ["weather", "temperature", "rain", "sunny", "cloudy"],
                "response": "I don't have real-time weather data, but you can check weather websites or apps for accurate information. Would you like me to help you with something else?"
            },
            "time": {
                "keywords": ["time", "clock", "hour", "minute", "date"],
                "response": "I don't have access to a real-time clock, but I can help you with other questions. You can also check your device's clock for the current time."
            },
            "help": {
                "keywords": ["help", "assist", "support", "guide"],
                "response": "I'm here to help! You can ask me about Python, AI, chatbots, technology, or just have a casual conversation. Type 'quit' to exit."
            }
        }
    
    def get_response(self, user_input):
        """Get knowledge-based response for user input"""
        user_input = user_input.lower()
        
        # Check each knowledge topic
        for topic, data in self.knowledge.items():
            keywords = data.get("keywords", [])
            if any(keyword in user_input for keyword in keywords):
                return data["response"]
        
        return None
    
    def add_knowledge(self, topic, keywords, response):
        """Add new knowledge to the base"""
        self.knowledge[topic] = {
            "keywords": keywords,
            "response": response
        }
        return f"Knowledge added: {topic}"
    
    def get_all_topics(self):
        """Get all available knowledge topics"""
        return list(self.knowledge.keys())
    
    def get_topic_count(self):
        """Get total number of topics"""
        return len(self.knowledge)