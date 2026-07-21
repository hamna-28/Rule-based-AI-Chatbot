"""
ChatBot Main Entry Point - Professional GUI
"""

import sys

def check_tkinter():
    """Check if tkinter is installed"""
    try:
        import tkinter
        return True
    except ImportError:
        return False

def main():
    """Main entry point"""
    print("\n" + "=" * 60)
    print("🚀 AI CHATBOT PRO - LAUNCHER".center(60))
    print("=" * 60)
    
    if not check_tkinter():
        print("\n❌ Tkinter is not installed!")
        print("\n📦 Installation Instructions:")
        print("  Ubuntu/Debian: sudo apt-get install python3-tk")
        print("  macOS: brew install python-tk")
        print("  Windows: tkinter usually comes with Python")
        sys.exit(1)
    
    try:
        from gui import run_gui
        print("\n✅ All dependencies found!")
        print("🚀 Launching AI ChatBot Pro...")
        print("-" * 60)
        print("\n💡 Keyboard Shortcuts:")
        print("  • Enter - Send message")
        print("  • Ctrl+F - Search messages")
        print("  • Ctrl+S - Export history")
        print("  • Esc - Exit application")
        print("\n" + "-" * 60 + "\n")
        
        run_gui()
        
    except ImportError as e:
        print(f"\n❌ Error: {e}")
        print("\n📁 Required files:")
        print("  • gui.py")
        print("  • bot.py")
        print("  • intent_handler.py")
        print("  • knowledge_base.py")
        print("  • conversation_logger.py")
        print("  • utils.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)