"""
Simple Rule-Based AI Chatbot
A basic conversational AI that uses pattern matching and predefined rules
"""

import re
import random
from datetime import datetime
import tkinter as tk
from tkinter import scrolledtext, ttk


class SimpleRuleBasedAI:
    def __init__(self):
        self.name = "APRIL"
        self.context = {}
        
        # Define rules as patterns and responses
        self.rules = {
            # Greetings
            r'\b(hi|hello|hey|greetings)\b': [
                f"Hello! I'm {self.name}, your rule-based AI assistant. How can I help you?",
                f"Hi there! {self.name} here. What can I do for you today?",
                "Hey! How can I assist you?"
            ],
            
            # Goodbye
            r'\b(bye|goodbye|see you|exit|quit)\b': [
                "Goodbye! Have a great day!",
                "See you later! Take care!",
                "Bye! Feel free to come back anytime!"
            ],
            
            # How are you
            r'\bhow are you\b': [
                "I'm just a program, but I'm functioning well! How about you?",
                "I'm doing great! Thanks for asking. How can I help you?",
                "All systems operational! What can I do for you?"
            ],
            
            # Name questions
            r'\b(what is your name|who are you|your name)\b': [
                f"I'm {self.name}, a simple rule-based AI assistant.",
                f"My name is {self.name}. I'm here to help you!",
                f"I go by {self.name}. Nice to meet you!"
            ],
            
            # Time
            r'\b(what time|current time|time is it)\b': [
                lambda: f"The current time is {datetime.now().strftime('%I:%M %p')}",
            ],
            
            # Date
            r'\b(what date|today\'s date|what day)\b': [
                lambda: f"Today is {datetime.now().strftime('%B %d, %Y')}",
            ],
            
            # Weather (mock response)
            r'\b(weather|temperature|forecast)\b': [
                "I don't have access to real weather data, but I hope it's nice where you are!",
                "I can't check the weather, but you could try a weather website or app!",
            ],
            
            # Help
            r'\b(help|what can you do|capabilities)\b': [
                "I can chat with you, tell you the time and date, and respond to various questions!",
                "I'm a rule-based AI. I can answer greetings, tell time, and have basic conversations!",
                "Try asking me about the time, date, or just chat with me!"
            ],
            
            # Thanks
            r'\b(thank|thanks|appreciate)\b': [
                "You're welcome!",
                "Happy to help!",
                "Anytime! Glad I could assist!",
                "My pleasure!"
            ],
            
            # Math operations
            r'calculate\s+(\d+)\s*\+\s*(\d+)': lambda match: f"{match.group(1)} + {match.group(2)} = {int(match.group(1)) + int(match.group(2))}",
            r'calculate\s+(\d+)\s*-\s*(\d+)': lambda match: f"{match.group(1)} - {match.group(2)} = {int(match.group(1)) - int(match.group(2))}",
            r'calculate\s+(\d+)\s*\*\s*(\d+)': lambda match: f"{match.group(1)} * {match.group(2)} = {int(match.group(1)) * int(match.group(2))}",
            r'calculate\s+(\d+)\s*/\s*(\d+)': lambda match: f"{match.group(1)} / {match.group(2)} = {int(match.group(1)) / int(match.group(2)):.2f}",
            
            # Jokes
            r'\b(joke|funny|make me laugh)\b': [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the programmer quit his job? Because he didn't get arrays!",
                "What do you call a bear with no teeth? A gummy bear!",
                "Why do programmers prefer dark mode? Because light attracts bugs!"
            ],
            
            # Age
            r'\bhow old are you\b': [
                "I was just created, so I'm very young!",
                "I don't age like humans do. I'm timeless!",
                "Age is just a number, especially for AI!"
            ],
            
            # Feelings
            r'\b(sad|depressed|unhappy)\b': [
                "I'm sorry you're feeling down. Remember, tough times don't last, but tough people do!",
                "It's okay to feel sad sometimes. Things will get better!",
                "I hope things improve for you soon. Stay strong!"
            ],
            
            r'\b(happy|excited|great|wonderful)\b': [
                "That's wonderful! I'm glad you're feeling good!",
                "Awesome! Positive vibes all around!",
                "That's great to hear! Keep that energy up!"
            ],
        }
    
    def process_input(self, user_input):
        """Process user input and generate a response based on rules"""
        user_input = user_input.lower().strip()
        
        # Check for exit commands
        if re.search(r'\b(bye|goodbye|exit|quit)\b', user_input):
            return self.get_response(user_input), True
        
        # Try to find a matching rule
        response = self.get_response(user_input)
        return response, False
    
    def get_response(self, user_input):
        """Get a response based on pattern matching"""
        for pattern, responses in self.rules.items():
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                # If responses is a list
                if isinstance(responses, list):
                    response = random.choice(responses)
                    # If the response is a lambda function
                    if callable(response):
                        return response()
                    return response
                # If response is a lambda function with match parameter
                elif callable(responses):
                    return responses(match)
        
        # Default response if no pattern matches
        default_responses = [
            "I'm not sure I understand. Can you rephrase that?",
            "That's interesting! Tell me more.",
            "I don't have a specific response for that. Try asking something else!",
            "Hmm, I'm still learning. Could you ask me something different?",
            "I didn't quite get that. Try asking about the time, date, or just chat with me!"
        ]
        return random.choice(default_responses)
    
    def chat(self):
        """Main chat loop"""
        print(f"\n{'='*60}")
        print(f"  Welcome to {self.name} - Simple Rule-Based AI Chatbot")
        print(f"{'='*60}")
        print("\nType 'bye', 'exit', or 'quit' to end the conversation.")
        print("Try: 'help' to see what I can do!\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    print(f"{self.name}: Please say something!\n")
                    continue
                
                response, should_exit = self.process_input(user_input)
                print(f"{self.name}: {response}\n")
                
                if should_exit:
                    break
                    
            except KeyboardInterrupt:
                print(f"\n{self.name}: Goodbye! (Interrupted)")
                break
            except Exception as e:
                print(f"{self.name}: Sorry, I encountered an error: {e}\n")


class ChatGUI:
    """GUI interface for the rule-based AI chatbot"""
    
    def __init__(self, root):
        self.root = root
        self.ai = SimpleRuleBasedAI()
        self.setup_gui()
    
    def setup_gui(self):
        """Setup the GUI components"""
        self.root.title(f"{self.ai.name} - Rule-Based AI Chatbot")
        self.root.geometry("700x600")
        self.root.configure(bg='#2C3E50')
        
        # Title Frame
        title_frame = tk.Frame(self.root, bg='#34495E', pady=10)
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            title_frame,
            text=f"🤖 {self.ai.name} - AI Assistant",
            font=('Arial', 18, 'bold'),
            bg='#34495E',
            fg='#ECF0F1'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Your Simple Rule-Based AI Companion",
            font=('Arial', 10),
            bg='#34495E',
            fg='#BDC3C7'
        )
        subtitle_label.pack()
        
        # Chat Display Area
        chat_frame = tk.Frame(self.root, bg='#2C3E50')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            font=('Arial', 11),
            bg='#ECF0F1',
            fg='#2C3E50',
            state=tk.DISABLED,
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for styling
        self.chat_display.tag_config('user', foreground='#2980B9', font=('Arial', 11, 'bold'))
        self.chat_display.tag_config('ai', foreground='#27AE60', font=('Arial', 11, 'bold'))
        self.chat_display.tag_config('system', foreground='#E74C3C', font=('Arial', 10, 'italic'))
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg='#2C3E50')
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.input_field = tk.Entry(
            input_frame,
            font=('Arial', 12),
            bg='#ECF0F1',
            fg='#2C3E50',
            relief=tk.FLAT,
            insertbackground='#2C3E50'
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, ipady=8, padx=(0, 5))
        self.input_field.bind('<Return>', lambda event: self.send_message())
        self.input_field.focus()
        
        self.send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            font=('Arial', 11, 'bold'),
            bg='#3498DB',
            fg='white',
            activebackground='#2980B9',
            activeforeground='white',
            relief=tk.FLAT,
            cursor='hand2',
            padx=20,
            pady=8
        )
        self.send_button.pack(side=tk.RIGHT)
        
        # Button Frame
        button_frame = tk.Frame(self.root, bg='#2C3E50')
        button_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.clear_button = tk.Button(
            button_frame,
            text="Clear Chat",
            command=self.clear_chat,
            font=('Arial', 10),
            bg='#E74C3C',
            fg='white',
            activebackground='#C0392B',
            activeforeground='white',
            relief=tk.FLAT,
            cursor='hand2',
            padx=15,
            pady=5
        )
        self.clear_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.help_button = tk.Button(
            button_frame,
            text="Help",
            command=self.show_help,
            font=('Arial', 10),
            bg='#9B59B6',
            fg='white',
            activebackground='#8E44AD',
            activeforeground='white',
            relief=tk.FLAT,
            cursor='hand2',
            padx=15,
            pady=5
        )
        self.help_button.pack(side=tk.LEFT)
        
        # Welcome message
        self.display_message("System", "Welcome! Type your message and press Enter or click Send.", 'system')
        self.display_message("System", "Try: 'hello', 'help', 'what time is it', 'tell me a joke', 'calculate 5 + 3'", 'system')
    
    def display_message(self, sender, message, tag=''):
        """Display a message in the chat window"""
        self.chat_display.config(state=tk.NORMAL)
        
        if sender == "You":
            self.chat_display.insert(tk.END, f"{sender}: ", 'user')
        elif sender == "System":
            self.chat_display.insert(tk.END, f"[{sender}] ", 'system')
        else:
            self.chat_display.insert(tk.END, f"{sender}: ", 'ai')
        
        self.chat_display.insert(tk.END, f"{message}\n\n")
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def send_message(self):
        """Send user message and get AI response"""
        user_input = self.input_field.get().strip()
        
        if not user_input:
            return
        
        # Display user message
        self.display_message("You", user_input, 'user')
        self.input_field.delete(0, tk.END)
        
        # Get AI response
        response, should_exit = self.ai.process_input(user_input)
        
        # Display AI response
        self.display_message(self.ai.name, response, 'ai')
        
        # Handle exit
        if should_exit:
            self.display_message("System", "Conversation ended. You can close the window or continue chatting.", 'system')
    
    def clear_chat(self):
        """Clear the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
        self.display_message("System", "Chat cleared! Start a new conversation.", 'system')
    
    def show_help(self):
        """Show help information"""
        help_text = (
            "I can help you with:\n"
            "• Greetings (hi, hello, hey)\n"
            "• Time and date\n"
            "• Simple math (calculate 10 + 5)\n"
            "• Jokes and fun\n"
            "• Basic conversation\n"
            "Type 'bye' or 'quit' to end the conversation!"
        )
        self.display_message(self.ai.name, help_text, 'ai')


def main():
    """Main function to run the AI chatbot"""
    # Ask user for GUI or console mode
    print("\n" + "="*50)
    print("  Simple Rule-Based AI Chatbot")
    print("="*50)
    print("\nChoose your interface:")
    print("1. GUI Mode (Graphical Interface)")
    print("2. Console Mode (Text-based)")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == "1":
        # Launch GUI
        root = tk.Tk()
        app = ChatGUI(root)
        root.mainloop()
    else:
        # Launch console mode
        ai = SimpleRuleBasedAI()
        ai.chat()


if __name__ == "__main__":
    main()
