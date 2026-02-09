"""
Demo script for Restaurant Order Taking Bot
Simulates a complete order conversation
"""

from restaurant_bot import OrderBot

def run_demo():
    """Run an automated demo of the bot"""
    print("\n" + "="*60)
    print("RESTAURANT ORDER TAKING BOT - DEMO")
    print("="*60 + "\n")
    
    bot = OrderBot()
    
    # Simulated conversation
    conversation = [
        ("", "Initial greeting"),
        ("show menu", "View full menu"),
        ("I'd like 2 burgers", "Order burgers"),
        ("extra cheese and well done", "Add customizations"),
        ("show beverages", "View beverages"),
        ("I'll have 2 cokes", "Order drinks"),
        ("show desserts", "View desserts"),
        ("add ice cream", "Order dessert"),
        ("chocolate", "Choose flavor"),
        ("I'm done", "Finish order"),
    ]
    
    # Initial greeting
    print("Bot: " + bot.handle_greeting(""))
    print()
    
    for user_input, description in conversation[1:]:
        print(f"[{description}]")
        print(f"You: {user_input}")
        response = bot.process_input(user_input)
        print(f"Bot: {response}")
        print()
    
    print("="*60)
    print("DEMO COMPLETED")
    print("="*60)
    print("\nTo try the interactive bot, run: python restaurant_bot.py")

if __name__ == "__main__":
    run_demo()
