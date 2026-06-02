"""
DecodeLabs Industrial Training Kit - Project 1
Rule-Based AI Chatbot
Author: AI Engineer (Intern)
Description: A simple yet effective rule-based chatbot demonstrating control flow and decision-making logic
"""

def get_bot_response(user_input):
    """
    Core chatbot logic: Processes user input and returns appropriate responses
    Uses explicit if-else rules for decision-making
    """
    user_input = user_input.strip().lower()
    
    # GREETING RULES
    if user_input in ["hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening"]:
        return "Hello! Welcome to DecodeLabs AI. How can I assist you today? 🤖"
    
    # NAME INQUIRY RULES
    elif user_input in ["who are you", "what is your name", "your name", "who r u"]:
        return "I'm your DecodeLabs AI Assistant, powered by rule-based logic. Nice to meet you!"
    
    # HELP REQUEST RULES
    elif user_input in ["help", "can you help", "i need help", "what can you do", "help me"]:
        return "I can help you with:\n• General questions\n• Project information\n• AI concepts\n• DecodeLabs details\nWhat would you like to know?"
    
    # PROJECT INFORMATION RULES
    elif "project" in user_input or "training" in user_input:
        if "project 1" in user_input or "chatbot" in user_input:
            return "Project 1: Rule-Based AI Chatbot - Your foundation in control flow and decision-making logic. You're currently working on this!"
        elif "project 2" in user_input:
            return "Project 2 will unlock after you complete Project 1. Keep working! 💪"
        else:
            return "DecodeLabs offers hands-on AI training starting with rule-based systems. Complete each project to unlock the next!"
    
    # DECODELABS INFORMATION RULES
    elif "decodelabs" in user_input or "company" in user_input:
        return "DecodeLabs is an Artificial Intelligence training institute in Greater Lucknow, India. We believe in learning through real-world projects! 🌍"
    
    # CONTACT INFORMATION RULES
    elif "contact" in user_input or "phone" in user_input or "email" in user_input:
        return "📞 Phone: +91 89330 06408\n📧 Email: decodelabs.tech@gmail.com\n🌐 Website: www.decodelabs.tech"
    
    # GRATITUDE RULES
    elif user_input in ["thanks", "thank you", "thank u", "appreciate it", "thanks for help"]:
        return "You're welcome! Happy to help. Let me know if you need anything else! 😊"
    
    # AFFIRMATIVE RULES
    elif user_input in ["yes", "yeah", "yep", "sure", "okay", "ok", "alright"]:
        return "Great! How else can I assist you?"
    
    # NEGATIVE RULES
    elif user_input in ["no", "nope", "nah", "not really", "no thanks"]:
        return "No problem! Feel free to ask if you change your mind. 👍"
    
    # HOW ARE YOU RULES
    elif "how are you" in user_input or "how r u" in user_input:
        return "I'm functioning perfectly as a rule-based AI! Thanks for asking. How are YOU doing? 😊"
    
    # SKILL-RELATED RULES
    elif "skill" in user_input or "learn" in user_input:
        return "Great! In this project you're learning:\n✓ Control Flow\n✓ Decision-Making Logic\n✓ Basic AI Concepts\n✓ Continuous Loop Design"
    
    # MOTIVATION/ENCOURAGEMENT RULES
    elif "tired" in user_input or "hard" in user_input or "difficult" in user_input:
        return "I understand it feels challenging, but you're doing great! Remember: every AI engineer started exactly where you are. Keep pushing! 💪"
    
    # PORTFOLIO/FUTURE RULES
    elif "portfolio" in user_input or "future" in user_input or "career" in user_input:
        return "Excellent mindset! Each project you complete builds your portfolio. Future employers will be impressed by your hands-on AI experience!"
    
    # DEFAULT RULE
    else:
        return f"Interesting input: '{user_input}'. I'm still learning, but I don't have a specific response for that yet. Try asking about:\n• DecodeLabs\n• Projects\n• My capabilities\n• How I work"


def display_welcome_banner():
    """Display welcome banner on startup"""
    print("\n" + "="*60)
    print("🤖  DECODELABS RULE-BASED AI CHATBOT  🤖")
    print("="*60)
    print("Project 1: Control Flow & Decision Making")
    print("Type 'exit' or 'quit' to leave the chat")
    print("Type 'help' to see what I can do")
    print("="*60 + "\n")


def display_goodbye_banner():
    """Display goodbye message on exit"""
    print("\n" + "="*60)
    print("Thank you for chatting with me! 👋")
    print("Keep building. Keep learning. You've got this! 🚀")
    print("="*60)
    print("📍 DecodeLabs | Greater Lucknow, India")
    print("📞 +91 89330 06408 | ✉ decodelabs.tech@gmail.com")
    print("🌐 www.decodelabs.tech")
    print("="*60 + "\n")


def main():
    """
    Main function: Runs the continuous chatbot loop
    Demonstrates infinite loop with exit condition
    """
    display_welcome_banner()
    
    while True:  # Continuous loop
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Handle empty input
            if not user_input:
                print("Bot: Please say something! 😊\n")
                continue
            
            # CHECK EXIT COMMANDS (Core Requirement)
            if user_input.lower() in ["exit", "quit", "bye", "goodbye", "leave"]:
                display_goodbye_banner()
                break  # Exit the loop
            
            # Get bot response using rule-based logic
            bot_response = get_bot_response(user_input)
            print(f"Bot: {bot_response}\n")
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\nBot: Interrupted. Thanks for chatting! Goodbye! 👋")
            display_goodbye_banner()
            break
        except Exception as e:
            print(f"Bot: An error occurred: {str(e)}. Please try again.\n")


if __name__ == "__main__":
    main()
