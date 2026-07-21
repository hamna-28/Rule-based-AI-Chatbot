import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, font, filedialog
from datetime import datetime
import threading
import json
from bot import ChatBot

class ChatBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI ChatBot Pro - Rule Based Assistant")
        self.root.geometry("1300x850")
        self.root.minsize(1100, 750)
        
        # Initialize variables
        self.message_count = 0
        self.is_processing = False
        self.is_about_shown = False
        
        # Premium Color Scheme
        self.colors = {
            'bg': '#f7f9fc',
            'primary': '#4A6CF7',
            'primary_dark': '#3A56D4',
            'primary_light': '#6B8AFF',
            'secondary': '#eef2f7',
            'user_bubble': '#4A6CF7',
            'user_bubble_text': '#ffffff',
            'bot_bubble': '#ffffff',
            'bot_bubble_text': '#1a2332',
            'text_light': '#ffffff',
            'text_dark': '#1a2332',
            'text_secondary': '#7a8a9e',
            'input_bg': '#ffffff',
            'border': '#e2e8f0',
            'hover': '#e8edf5',
            'success': '#34d399',
            'error': '#f87171',
            'warning': '#fbbf24',
            'card_bg': '#ffffff',
            'header_text': '#ffffff',
            'badge_bg': '#3A56D4',
            'badge_text': '#ffffff',
            'status_online': '#34d399',
            'avatar_bot': '#4A6CF7',
            'avatar_user': '#6B8AFF',
            'shadow': '#d1d9e6',
            'message_bg': '#f0f4ff',
            'input_border': '#4A6CF7'
        }
        
        # Initialize chatbot
        self.bot = ChatBot()
        
        # Setup styles
        self.setup_styles()
        
        # Create UI
        self.create_widgets()
        
        # Bind events
        self.bind_events()
        
        # Show initial welcome
        self.show_welcome()
        
        # Focus on input
        self.input_text.focus_set()
        
    def setup_styles(self):
        """Configure custom styles"""
        self.root.configure(bg=self.colors['bg'])
        
        # Custom fonts
        self.font_family = "Segoe UI"
        self.title_font = font.Font(family=self.font_family, size=20, weight="bold")
        self.message_font = font.Font(family=self.font_family, size=11)
        self.input_font = font.Font(family=self.font_family, size=11)
        self.small_font = font.Font(family=self.font_family, size=9)
        self.heading_font = font.Font(family=self.font_family, size=11, weight="bold")
        
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Header
        self.create_header()
        
        # Main content - Full width chat
        self.create_main_content()
        
        # Input area
        self.create_input_area()
        
        # Status bar
        self.create_status_bar()
        
    def create_header(self):
        """Create premium header with gradient effect"""
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], height=75)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        # Left side - Branding
        left_frame = tk.Frame(header_frame, bg=self.colors['primary'])
        left_frame.pack(side=tk.LEFT, padx=30, pady=12)
        
        # Logo with gradient circle
        logo_bg = tk.Frame(
            left_frame, 
            bg=self.colors['primary_light'], 
            width=45, 
            height=45
        )
        logo_bg.pack(side=tk.LEFT)
        logo_bg.pack_propagate(False)
        
        logo_label = tk.Label(
            logo_bg,
            text="✨",
            font=("Segoe UI", 24),
            bg=self.colors['primary_light']
        )
        logo_label.pack(expand=True)
        
        # Title
        title_label = tk.Label(
            left_frame,
            text="AI ChatBot Pro",
            font=("Segoe UI", 22, "bold"),
            bg=self.colors['primary'],
            fg=self.colors['header_text']
        )
        title_label.pack(side=tk.LEFT, padx=(15, 0))
        
        # Version badge with modern style
        version_badge = tk.Label(
            left_frame,
            text="v2.0",
            font=("Segoe UI", 8, "bold"),
            bg=self.colors['badge_bg'],
            fg=self.colors['badge_text'],
            padx=12,
            pady=4,
            relief=tk.FLAT
        )
        version_badge.pack(side=tk.LEFT, padx=(12, 0))
        
        # Status indicator with pulse effect
        status_frame = tk.Frame(left_frame, bg=self.colors['primary'])
        status_frame.pack(side=tk.LEFT, padx=(25, 0))
        
        online_dot = tk.Label(
            status_frame,
            text="●",
            font=("Segoe UI", 12),
            bg=self.colors['primary'],
            fg=self.colors['status_online']
        )
        online_dot.pack(side=tk.LEFT)
        
        self.status_indicator = tk.Label(
            status_frame,
            text=" Online",
            font=("Segoe UI", 10),
            bg=self.colors['primary'],
            fg=self.colors['header_text']
        )
        self.status_indicator.pack(side=tk.LEFT, padx=(5, 0))
        
        # Right side - Premium header buttons
        control_frame = tk.Frame(header_frame, bg=self.colors['primary'])
        control_frame.pack(side=tk.RIGHT, padx=25)
        
        header_buttons = [
            ("ℹ️ About", self.show_about),
            ("📋 History", self.show_history),
            ("🔍 Search", self.show_search_dialog),
            ("💾 Export", self.export_history),
            ("📊 Stats", self.show_stats),
            ("🗑️ Clear", self.clear_chat)
        ]
        
        for text, command in header_buttons:
            btn = tk.Button(
                control_frame,
                text=text,
                command=command,
                bg=self.colors['primary_light'],
                fg='white',
                padx=16,
                pady=7,
                cursor='hand2',
                relief=tk.FLAT,
                font=("Segoe UI", 9, "bold")
            )
            btn.pack(side=tk.LEFT, padx=5)
            
            # Modern hover effect
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=self.colors['primary_dark'], transform="scale(1.05)"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=self.colors['primary_light']))
            
    def create_main_content(self):
        """Create full-width chat display with premium styling"""
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Chat container with shadow effect using frame border
        chat_container = tk.Frame(
            main_frame,
            bg=self.colors['card_bg'],
            relief=tk.FLAT,
            bd=0
        )
        chat_container.pack(fill=tk.BOTH, expand=True)
        
        # Chat display
        self.create_chat_display(chat_container)
        
    def create_chat_display(self, parent):
        """Create premium chat display area"""
        # Chat frame
        self.chat_frame = tk.Frame(parent, bg=self.colors['message_bg'])
        self.chat_frame.pack(fill=tk.BOTH, expand=True)
        
        # Canvas for scrolling
        self.canvas = tk.Canvas(
            self.chat_frame,
            bg=self.colors['message_bg'],
            highlightthickness=0
        )
        
        # Premium scrollbar
        self.scrollbar = ttk.Scrollbar(
            self.chat_frame,
            orient=tk.VERTICAL,
            command=self.canvas.yview
        )
        
        # Messages frame
        self.messages_frame = tk.Frame(self.canvas, bg=self.colors['message_bg'])
        self.messages_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window(
            (0, 0),
            window=self.messages_frame,
            anchor="nw",
            width=self.canvas.winfo_width()
        )
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Pack
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.bind('<Configure>', self.on_canvas_configure)
        
        # Premium typing indicator
        self.typing_frame = tk.Frame(parent, bg=self.colors['message_bg'], height=40)
        self.typing_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.typing_label = tk.Label(
            self.typing_frame,
            text="",
            font=("Segoe UI", 10, "italic"),
            bg=self.colors['message_bg'],
            fg=self.colors['text_secondary']
        )
        self.typing_label.pack(side=tk.LEFT, padx=15)
        
    def create_input_area(self):
        """Create premium input area"""
        input_frame = tk.Frame(self.root, bg=self.colors['bg'], height=95)
        input_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=20, pady=(0, 20))
        input_frame.pack_propagate(False)
        
        # Premium input container
        input_container = tk.Frame(
            input_frame,
            bg=self.colors['input_bg'],
            relief=tk.FLAT,
            bd=0,
            highlightthickness=2,
            highlightcolor=self.colors['input_border'],
            highlightbackground=self.colors['input_border']
        )
        input_container.pack(fill=tk.X, side=tk.LEFT, expand=True, padx=(0, 15))
        
        # Text input with premium style
        self.input_text = tk.Text(
            input_container,
            font=self.input_font,
            height=2,
            wrap=tk.WORD,
            relief=tk.FLAT,
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark'],
            padx=20,
            pady=14
        )
        self.input_text.pack(fill=tk.BOTH, expand=True)
        
        # Premium placeholder
        self.placeholder = "Type your message here... Press Enter to send"
        self.input_text.insert("1.0", self.placeholder)
        self.input_text.config(fg=self.colors['text_secondary'])
        self.input_text.bind('<FocusIn>', self.on_focus_in)
        self.input_text.bind('<FocusOut>', self.on_focus_out)
        
        # Premium send button
        send_frame = tk.Frame(input_frame, bg=self.colors['bg'])
        send_frame.pack(side=tk.RIGHT)
        
        self.send_btn = tk.Button(
            send_frame,
            text="Send Message →",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['primary'],
            fg='white',
            padx=35,
            pady=16,
            cursor='hand2',
            command=self.send_message,
            relief=tk.FLAT,
            activebackground=self.colors['primary_dark'],
            activeforeground='white'
        )
        self.send_btn.pack()
        
        # Premium hover effect
        self.send_btn.bind("<Enter>", lambda e: self.send_btn.configure(
            bg=self.colors['primary_dark'],
            padx=38
        ))
        self.send_btn.bind("<Leave>", lambda e: self.send_btn.configure(
            bg=self.colors['primary'],
            padx=35
        ))
        
        # Premium quick actions
        quick_frame = tk.Frame(input_frame, bg=self.colors['bg'])
        quick_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))
        
        quick_actions = [
            ("👋 Hello", "Hello"),
            ("❓ Help", "Help"),
            ("🤖 AI", "Tell me about AI"),
            ("🐍 Python", "What is Python?"),
            ("💬 Chatbot", "What is a chatbot?")
        ]
        
        for text, command in quick_actions:
            btn = tk.Button(
                quick_frame,
                text=text,
                font=("Segoe UI", 9),
                bg=self.colors['secondary'],
                fg=self.colors['text_dark'],
                padx=16,
                pady=6,
                cursor='hand2',
                relief=tk.FLAT,
                command=lambda cmd=command: self.quick_send(cmd)
            )
            btn.pack(side=tk.LEFT, padx=4)
            
            # Premium hover effect
            btn.bind("<Enter>", lambda e, b=btn: b.configure(
                bg=self.colors['primary'],
                fg='white'
            ))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(
                bg=self.colors['secondary'],
                fg=self.colors['text_dark']
            ))
            
    def create_status_bar(self):
        """Create premium status bar"""
        self.status_frame = tk.Frame(self.root, bg=self.colors['secondary'], height=35)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Left status
        status_left = tk.Frame(self.status_frame, bg=self.colors['secondary'])
        status_left.pack(side=tk.LEFT, padx=20)
        
        status_dot = tk.Label(
            status_left,
            text="●",
            font=("Segoe UI", 10),
            bg=self.colors['secondary'],
            fg=self.colors['success']
        )
        status_dot.pack(side=tk.LEFT)
        
        self.status_label = tk.Label(
            status_left,
            text=" Ready • Bot Online",
            font=("Segoe UI", 9),
            bg=self.colors['secondary'],
            fg=self.colors['text_dark']
        )
        self.status_label.pack(side=tk.LEFT, padx=(8, 0))
        
        # Progress
        self.progress = ttk.Progressbar(
            self.status_frame,
            mode='indeterminate',
            length=150,
            style="TProgressbar"
        )
        self.progress.pack(side=tk.LEFT, padx=20)
        self.progress.pack_forget()
        
        # Right stats with premium styling
        stats_frame = tk.Frame(self.status_frame, bg=self.colors['secondary'])
        stats_frame.pack(side=tk.RIGHT, padx=20)
        
        # Message count with icon
        self.convo_count_label = tk.Label(
            stats_frame,
            text="💬 0 conversations",
            font=("Segoe UI", 9),
            bg=self.colors['secondary'],
            fg=self.colors['text_dark']
        )
        self.convo_count_label.pack(side=tk.RIGHT, padx=10)
        
        # Separator
        sep = tk.Label(
            stats_frame,
            text="|",
            font=("Segoe UI", 9),
            bg=self.colors['secondary'],
            fg=self.colors['text_secondary']
        )
        sep.pack(side=tk.RIGHT, padx=10)
        
        # Knowledge count
        knowledge_label = tk.Label(
            stats_frame,
            text=f"📚 {self.bot.knowledge_base.get_topic_count()} topics",
            font=("Segoe UI", 9),
            bg=self.colors['secondary'],
            fg=self.colors['text_secondary']
        )
        knowledge_label.pack(side=tk.RIGHT)
        
    def bind_events(self):
        """Bind keyboard events"""
        self.input_text.bind('<Return>', self.on_enter_pressed)
        self.input_text.bind('<Shift-Return>', lambda e: None)
        self.root.bind('<Escape>', lambda e: self.root.quit())
        self.root.bind('<Control-s>', lambda e: self.export_history())
        self.root.bind('<Control-f>', lambda e: self.show_search_dialog())
        self.root.bind('<Control-h>', lambda e: self.show_history())
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        
    def on_enter_pressed(self, event):
        """Handle Enter key"""
        if not event.state & 0x1:
            self.send_message()
            return "break"
        return None
        
    def on_focus_in(self, event):
        """Handle focus in"""
        if self.input_text.get("1.0", tk.END).strip() == self.placeholder:
            self.input_text.delete("1.0", tk.END)
            self.input_text.config(fg=self.colors['text_dark'])
            
    def on_focus_out(self, event):
        """Handle focus out"""
        if not self.input_text.get("1.0", tk.END).strip():
            self.input_text.insert("1.0", self.placeholder)
            self.input_text.config(fg=self.colors['text_secondary'])
        
    def on_canvas_configure(self, event):
        """Handle canvas resize"""
        self.canvas.itemconfig(1, width=event.width)
        
    def on_mousewheel(self, event):
        """Handle mouse wheel"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
    def show_welcome(self):
        """Show premium welcome message"""
        welcome_msg = (
            "✨ Welcome to AI ChatBot Pro!\n\n"
            "💬 Start chatting by typing your message below.\n"
            "📋 Click 'History' to view past conversations.\n"
            "ℹ️ Click 'About' to learn more about features."
        )
        self.add_message("Bot", welcome_msg, is_bot=True)
        self.is_about_shown = False
        
    def show_about(self):
        """Show premium about information"""
        # Clear messages
        for widget in self.messages_frame.winfo_children():
            widget.destroy()
        
        about_msg = (
            "✨ AI ChatBot Pro\n"
            "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Version 2.0\n\n"
            "📌 About\n"
            "─────────\n"
            "AI ChatBot Pro is a rule-based conversational assistant\n"
            "designed to provide intelligent responses and helpful\n"
            "information across various topics.\n\n"
            "⚡ Features\n"
            "───────────\n"
            "• Knowledge base with 6+ topics\n"
            "• Intent recognition\n"
            "• Conversation history\n"
            "• Search functionality\n"
            "• Export conversations\n"
            "• Premium interface\n\n"
            "🚀 How to Use\n"
            "─────────────\n"
            "• Type your message and press Enter\n"
            "• Use quick actions for common questions\n"
            "• Click History to view past conversations\n"
            "• Click Stats to see bot analytics\n\n"
            "⌨️ Keyboard Shortcuts\n"
            "────────────────────\n"
            "Enter     : Send message\n"
            "Ctrl+F    : Search\n"
            "Ctrl+H    : History\n"
            "Ctrl+S    : Export\n"
            "Esc       : Exit\n\n"
            "📊 Statistics\n"
            "─────────────\n"
            f"Knowledge Topics : {self.bot.knowledge_base.get_topic_count()}\n"
            f"Intents          : {self.bot.intent_handler.get_intent_count()}\n"
            f"Messages         : {self.message_count}\n"
            "Status           : Active\n"
            "Version          : 2.0 Pro"
        )
        
        self.add_message("Bot", about_msg, is_bot=True)
        self.message_count = 1
        self.is_about_shown = True
        self.update_message_count()
        
    def send_message(self):
        """Send user message"""
        if self.is_processing:
            return
            
        message = self.input_text.get("1.0", tk.END).strip()
        
        if not message or message == self.placeholder:
            return
        
        # If about was shown, clear it and start fresh
        if self.is_about_shown:
            for widget in self.messages_frame.winfo_children():
                widget.destroy()
            self.message_count = 0
            self.is_about_shown = False
        
        # Clear input
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", self.placeholder)
        self.input_text.config(fg=self.colors['text_secondary'])
        
        # Add user message
        self.add_message("You", message, is_bot=False)
        self.message_count += 1
        
        # Show progress
        self.progress.pack(side=tk.LEFT, padx=20)
        self.progress.start(10)
        self.send_btn.config(state=tk.DISABLED, text="⏳ Sending...")
        self.status_label.config(text=" Processing • Bot Thinking")
        self.typing_label.config(text="🤖 Bot is typing...")
        self.is_processing = True
        
        # Process in thread
        threading.Thread(
            target=self.process_message,
            args=(message,),
            daemon=True
        ).start()
        
    def process_message(self, message):
        """Process message in background"""
        try:
            response = self.bot.process_input(message)
            self.root.after(0, self.display_response, response)
        except Exception as e:
            self.root.after(0, self.display_response, f"⚠️ Error: {str(e)}")
            
    def display_response(self, response):
        """Display bot response"""
        self.add_message("Bot", response, is_bot=True)
        
        # Re-enable controls
        self.send_btn.config(state=tk.NORMAL, text="Send Message →")
        self.status_label.config(text=" Ready • Bot Online")
        self.typing_label.config(text="")
        self.is_processing = False
        
        self.progress.stop()
        self.progress.pack_forget()
        
        # Update stats
        self.update_message_count()
        
        # Focus on input
        self.input_text.focus_set()
        
    def add_message(self, sender, message, is_bot=False):
        """Add premium message bubble"""
        msg_frame = tk.Frame(self.messages_frame, bg=self.colors['message_bg'])
        msg_frame.pack(fill=tk.X, pady=10, padx=25)
        
        if is_bot:
            bubble_color = self.colors['bot_bubble']
            text_color = self.colors['bot_bubble_text']
            
            # Premium avatar with gradient
            avatar_frame = tk.Frame(msg_frame, bg=self.colors['message_bg'])
            avatar_frame.pack(side=tk.LEFT, padx=(0, 15))
            
            avatar_bg = tk.Frame(
                avatar_frame,
                bg=self.colors['avatar_bot'],
                width=40,
                height=40
            )
            avatar_bg.pack()
            avatar_bg.pack_propagate(False)
            
            avatar = tk.Label(
                avatar_bg,
                text="🤖",
                font=("Segoe UI", 18),
                bg=self.colors['avatar_bot']
            )
            avatar.pack(expand=True)
            
            name_label = tk.Label(
                avatar_frame,
                text="Assistant",
                font=("Segoe UI", 8, "bold"),
                bg=self.colors['message_bg'],
                fg=self.colors['primary']
            )
            name_label.pack()
            
        else:
            bubble_color = self.colors['user_bubble']
            text_color = self.colors['user_bubble_text']
            
            # Premium avatar with gradient
            avatar_frame = tk.Frame(msg_frame, bg=self.colors['message_bg'])
            avatar_frame.pack(side=tk.RIGHT, padx=(15, 0))
            
            avatar_bg = tk.Frame(
                avatar_frame,
                bg=self.colors['avatar_user'],
                width=40,
                height=40
            )
            avatar_bg.pack()
            avatar_bg.pack_propagate(False)
            
            avatar = tk.Label(
                avatar_bg,
                text="👤",
                font=("Segoe UI", 18),
                bg=self.colors['avatar_user']
            )
            avatar.pack(expand=True)
            
            name_label = tk.Label(
                avatar_frame,
                text="You",
                font=("Segoe UI", 8, "bold"),
                bg=self.colors['message_bg'],
                fg=self.colors['text_secondary']
            )
            name_label.pack()
        
        # Premium message bubble with shadow effect
        bubble = tk.Frame(
            msg_frame,
            bg=bubble_color,
            relief=tk.FLAT,
            bd=0
        )
        
        if is_bot:
            bubble.pack(side=tk.LEFT, fill=tk.X, expand=True)
        else:
            bubble.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        # Message text with premium styling
        msg_label = tk.Label(
            bubble,
            text=message,
            font=self.message_font,
            bg=bubble_color,
            fg=text_color,
            wraplength=650,
            justify=tk.LEFT if is_bot else tk.RIGHT,
            padx=20,
            pady=14
        )
        msg_label.pack(fill=tk.X)
        
        # Premium timestamp
        timestamp = datetime.now().strftime("%I:%M %p")
        time_label = tk.Label(
            msg_frame,
            text=timestamp,
            font=("Segoe UI", 8),
            bg=self.colors['message_bg'],
            fg=self.colors['text_secondary']
        )
        
        if is_bot:
            time_label.pack(side=tk.LEFT, padx=(62, 0))
        else:
            time_label.pack(side=tk.RIGHT, padx=(0, 62))
        
        # Auto scroll
        self.root.after(100, self.scroll_to_bottom)
        
    def scroll_to_bottom(self):
        """Scroll to bottom"""
        self.canvas.yview_moveto(1.0)
        
    def update_message_count(self):
        """Update message count"""
        self.convo_count_label.config(text=f"💬 {self.message_count} conversations")
        
    def show_history(self):
        """Show conversation history"""
        history = self.bot.get_history(limit=100)
        
        if not history:
            messagebox.showinfo("📋 History", "No conversation history yet.\n\nStart chatting to build your history!")
            return
        
        # Premium history window
        history_window = tk.Toplevel(self.root)
        history_window.title("📋 Conversation History")
        history_window.geometry("950x700")
        history_window.configure(bg=self.colors['bg'])
        history_window.transient(self.root)
        history_window.grab_set()
        
        # Header
        header = tk.Frame(history_window, bg=self.colors['primary'], height=60)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="📋 Conversation History",
            font=("Segoe UI", 16, "bold"),
            bg=self.colors['primary'],
            fg='white'
        ).pack(side=tk.LEFT, padx=25, pady=15)
        
        tk.Label(
            header,
            text=f"Total: {len(history)} messages",
            font=("Segoe UI", 11),
            bg=self.colors['primary'],
            fg='white'
        ).pack(side=tk.LEFT, padx=15, pady=15)
        
        # Controls
        control_frame = tk.Frame(history_window, bg=self.colors['bg'])
        control_frame.pack(fill=tk.X, padx=20, pady=15)
        
        # Export button
        export_btn = tk.Button(
            control_frame,
            text="💾 Export",
            command=self.export_history,
            bg=self.colors['primary'],
            fg='white',
            padx=20,
            pady=7,
            cursor='hand2',
            relief=tk.FLAT,
            font=("Segoe UI", 9, "bold")
        )
        export_btn.pack(side=tk.RIGHT, padx=5)
        
        close_btn = tk.Button(
            control_frame,
            text="✕ Close",
            command=history_window.destroy,
            bg=self.colors['secondary'],
            fg=self.colors['text_dark'],
            padx=20,
            pady=7,
            cursor='hand2',
            relief=tk.FLAT,
            font=("Segoe UI", 9)
        )
        close_btn.pack(side=tk.RIGHT, padx=5)
        
        # Text area
        text_area = scrolledtext.ScrolledText(
            history_window,
            wrap=tk.WORD,
            font=("Segoe UI", 10),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark'],
            padx=15,
            pady=15
        )
        text_area.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        for i, entry in enumerate(history, 1):
            text_area.insert(tk.END, f"[{i}] {entry['timestamp']}\n")
            text_area.insert(tk.END, f"👤 You: {entry['user']}\n")
            text_area.insert(tk.END, f"🤖 Bot: {entry['bot']}\n")
            if entry.get('intent'):
                text_area.insert(tk.END, f"🎯 Intent: {entry['intent']}\n")
            text_area.insert(tk.END, "─" * 70 + "\n\n")
        
        text_area.config(state=tk.DISABLED)
        
    def show_search_dialog(self):
        """Show search dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("🔍 Search Messages")
        dialog.geometry("750x550")
        dialog.configure(bg=self.colors['bg'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Header
        header = tk.Frame(dialog, bg=self.colors['primary'], height=50)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="🔍 Search Messages",
            font=("Segoe UI", 14, "bold"),
            bg=self.colors['primary'],
            fg='white'
        ).pack(side=tk.LEFT, padx=25, pady=10)
        
        # Search input
        input_frame = tk.Frame(dialog, bg=self.colors['bg'])
        input_frame.pack(fill=tk.X, padx=25, pady=20)
        
        search_entry = tk.Entry(
            input_frame,
            width=50,
            font=("Segoe UI", 11),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark']
        )
        search_entry.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        search_entry.focus_set()
        
        # Results
        results_text = scrolledtext.ScrolledText(
            dialog,
            wrap=tk.WORD,
            font=("Segoe UI", 10),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark']
        )
        results_text.pack(fill=tk.BOTH, expand=True, padx=25, pady=(0, 20))
        
        def do_search():
            query = search_entry.get().strip()
            if not query:
                return
            
            results_text.delete(1.0, tk.END)
            results = self.bot.search_history(query)
            
            if results:
                results_text.insert(tk.END, f"🔍 Found {len(results)} results for '{query}'\n\n")
                results_text.insert(tk.END, "═" * 60 + "\n\n")
                for entry in results:
                    results_text.insert(tk.END, f"[{entry['timestamp']}]\n")
                    results_text.insert(tk.END, f"👤 You: {entry['user']}\n")
                    results_text.insert(tk.END, f"🤖 Bot: {entry['bot']}\n")
                    if entry.get('intent'):
                        results_text.insert(tk.END, f"🎯 Intent: {entry['intent']}\n")
                    results_text.insert(tk.END, "─" * 60 + "\n\n")
            else:
                results_text.insert(tk.END, f"❌ No results found for '{query}'")
        
        search_entry.bind('<Return>', lambda e: do_search())
        
        # Buttons
        btn_frame = tk.Frame(dialog, bg=self.colors['bg'])
        btn_frame.pack(pady=(0, 20))
        
        tk.Button(
            btn_frame,
            text="🔍 Search",
            command=do_search,
            bg=self.colors['primary'],
            fg='white',
            padx=30,
            pady=8,
            cursor='hand2',
            relief=tk.FLAT,
            font=("Segoe UI", 10, "bold")
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame,
            text="✕ Close",
            command=dialog.destroy,
            bg=self.colors['secondary'],
            fg=self.colors['text_dark'],
            padx=30,
            pady=8,
            cursor='hand2',
            relief=tk.FLAT,
            font=("Segoe UI", 10)
        ).pack(side=tk.LEFT, padx=5)
        
    def clear_chat(self):
        """Clear all messages"""
        if messagebox.askyesno("Clear Chat", "Are you sure you want to clear all messages?"):
            for widget in self.messages_frame.winfo_children():
                widget.destroy()
            self.show_welcome()
            self.message_count = 0
            self.update_message_count()
            self.bot.logger.clear_history()
            self.status_label.config(text=" Chat cleared • Bot Online")
            messagebox.showinfo("✅ Success", "Chat cleared successfully!")
            
    def show_stats(self):
        """Show detailed statistics"""
        history = self.bot.get_history()
        stats = self.bot.show_status()
        
        detailed_stats = f"""
╔══════════════════════════════════════════════════════════════╗
║                    📊 DETAILED STATISTICS                    ║
╚══════════════════════════════════════════════════════════════╝

{stats}

┌──────────────────────────────────────────────────────────────┐
│                      📈 ADDITIONAL STATS                     │
├──────────────────────────────────────────────────────────────┤
│  • Total Messages:        {len(history):<3}                                    │
│  • Knowledge Topics:      {self.bot.knowledge_base.get_topic_count():<3}                                    │
│  • Intents:               {self.bot.intent_handler.get_intent_count():<3}                                    │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                      💡 BOT INFORMATION                      │
├──────────────────────────────────────────────────────────────┤
│  • Status:               Active                             │
│  • Version:              2.0 Pro                            │
│  • Response Speed:       ~0.5s                              │
└──────────────────────────────────────────────────────────────┘

🎯 Intent Distribution:
{self.get_intent_distribution()}
        """
        
        messagebox.showinfo("📊 Bot Statistics", detailed_stats)
        
    def get_intent_distribution(self):
        """Get intent distribution"""
        history = self.bot.get_history()
        intent_counts = {}
        
        for entry in history:
            intent = entry.get('intent', 'unknown')
            intent_counts[intent] = intent_counts.get(intent, 0) + 1
        
        if not intent_counts:
            return "No data available yet."
        
        result = ""
        for intent, count in sorted(intent_counts.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / len(history)) * 100
            result += f"  • {intent}: {count} ({percentage:.1f}%)\n"
        
        return result
        
    def export_history(self):
        """Export conversation history"""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[
                ("JSON files", "*.json"),
                ("Text files", "*.txt"),
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ],
            title="Export Conversation History"
        )
        
        if file_path:
            try:
                self.bot.logger.export_history(file_path)
                messagebox.showinfo(
                    "✅ Export Successful",
                    f"Conversation history exported to:\n{file_path}"
                )
            except Exception as e:
                messagebox.showerror(
                    "❌ Export Failed",
                    f"Error exporting history:\n{str(e)}"
                )
        
    def quick_send(self, message):
        """Send quick action message"""
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", message)
        self.input_text.config(fg=self.colors['text_dark'])
        self.send_message()

def run_gui():
    """Run the GUI application"""
    root = tk.Tk()
    app = ChatBotGUI(root)
    root.mainloop()

if __name__ == "__main__":
    run_gui()