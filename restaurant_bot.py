"""
Restaurant Order Taking Bot - Rule-Based Expert System
A conversational AI system for taking restaurant orders
"""

class MenuItem:
    """Represents a menu item with its properties"""
    def __init__(self, name, category, price, customizations=None, dietary_info=None):
        self.name = name
        self.category = category
        self.price = price
        self.customizations = customizations or []
        self.dietary_info = dietary_info or []

class Order:
    """Represents a customer order"""
    def __init__(self):
        self.items = []
        self.special_requests = []
        self.customer_info = {}
        
    def add_item(self, item, quantity=1, customizations=None):
        self.items.append({
            'item': item,
            'quantity': quantity,
            'customizations': customizations or []
        })
    
    def get_total(self):
        return sum(item['item'].price * item['quantity'] for item in self.items)
    
    def get_summary(self):
        summary = "\n=== ORDER SUMMARY ===\n"
        for idx, item in enumerate(self.items, 1):
            summary += f"{idx}. {item['item'].name} x{item['quantity']} - ${item['item'].price * item['quantity']:.2f}\n"
            if item['customizations']:
                summary += f"   Customizations: {', '.join(item['customizations'])}\n"
        summary += f"\nTotal: ${self.get_total():.2f}\n"
        return summary

class RestaurantMenu:
    """Restaurant menu with all available items"""
    def __init__(self):
        self.items = self._initialize_menu()
    
    def _initialize_menu(self):
        return {
            # Appetizers
            'spring rolls': MenuItem('Spring Rolls', 'appetizer', 6.99, 
                                    ['vegetarian option', 'extra sauce'], ['vegetarian']),
            'chicken wings': MenuItem('Chicken Wings', 'appetizer', 9.99,
                                     ['mild', 'medium', 'hot', 'extra crispy']),
            'mozzarella sticks': MenuItem('Mozzarella Sticks', 'appetizer', 7.99,
                                         ['marinara sauce', 'ranch dressing'], ['vegetarian']),
            
            # Main Courses
            'burger': MenuItem('Classic Burger', 'main', 12.99,
                              ['no onions', 'extra cheese', 'well done', 'medium', 'rare']),
            'pizza': MenuItem('Margherita Pizza', 'main', 14.99,
                             ['extra cheese', 'thin crust', 'thick crust', 'gluten-free'], ['vegetarian']),
            'pasta': MenuItem('Spaghetti Carbonara', 'main', 13.99,
                             ['extra parmesan', 'no bacon', 'whole wheat']),
            'steak': MenuItem('Grilled Steak', 'main', 24.99,
                             ['rare', 'medium-rare', 'medium', 'well done']),
            'salad': MenuItem('Caesar Salad', 'main', 10.99,
                             ['no croutons', 'extra dressing', 'grilled chicken'], ['vegetarian']),
            
            # Beverages
            'coke': MenuItem('Coca Cola', 'beverage', 2.99),
            'water': MenuItem('Bottled Water', 'beverage', 1.99),
            'coffee': MenuItem('Coffee', 'beverage', 3.49, ['decaf', 'extra shot']),
            'juice': MenuItem('Fresh Juice', 'beverage', 4.99, ['orange', 'apple', 'cranberry']),
            
            # Desserts
            'ice cream': MenuItem('Ice Cream', 'dessert', 5.99,
                                 ['chocolate', 'vanilla', 'strawberry'], ['vegetarian']),
            'cake': MenuItem('Chocolate Cake', 'dessert', 6.99, ['extra frosting'], ['vegetarian']),
        }
    
    def search_item(self, query):
        """Search for menu items by name"""
        query = query.lower()
        matches = []
        for key, item in self.items.items():
            if query in key or query in item.name.lower():
                matches.append(item)
        return matches
    
    def get_item(self, name):
        """Get specific menu item"""
        return self.items.get(name.lower())
    
    def get_category(self, category):
        """Get all items in a category"""
        return [item for item in self.items.values() if item.category == category]

class KnowledgeBase:
    """Rule-based knowledge base for order processing"""
    
    @staticmethod
    def validate_order(order):
        """Validate order completeness"""
        rules = []
        
        if not order.items:
            rules.append("Order is empty. Please add items.")
        
        has_main = any(item['item'].category == 'main' for item in order.items)
        if not has_main:
            rules.append("Consider adding a main course to your order.")
        
        has_beverage = any(item['item'].category == 'beverage' for item in order.items)
        if not has_beverage:
            rules.append("Would you like to add a beverage?")
        
        return rules
    
    @staticmethod
    def suggest_items(order, menu):
        """Suggest complementary items based on current order"""
        suggestions = []
        
        categories_ordered = set(item['item'].category for item in order.items)
        
        if 'main' in categories_ordered and 'beverage' not in categories_ordered:
            suggestions.append("How about a refreshing beverage with your meal?")
        
        if 'main' in categories_ordered and 'dessert' not in categories_ordered:
            suggestions.append("Would you like to try our delicious desserts?")
        
        if 'appetizer' not in categories_ordered:
            suggestions.append("Start with one of our appetizers?")
        
        return suggestions
    
    @staticmethod
    def check_dietary_restrictions(item, restrictions):
        """Check if item matches dietary restrictions"""
        if not restrictions:
            return True
        
        for restriction in restrictions:
            if restriction.lower() in [d.lower() for d in item.dietary_info]:
                return True
        return False

class OrderBot:
    """Main conversational bot for order taking"""
    
    def __init__(self):
        self.menu = RestaurantMenu()
        self.order = Order()
        self.knowledge_base = KnowledgeBase()
        self.state = 'greeting'
        self.context = {}
        
    def process_input(self, user_input):
        """Process user input and generate response"""
        user_input = user_input.lower().strip()
        
        # State machine for conversation flow
        if self.state == 'greeting':
            return self.handle_greeting(user_input)
        elif self.state == 'ordering':
            return self.handle_ordering(user_input)
        elif self.state == 'customization':
            return self.handle_customization(user_input)
        elif self.state == 'confirmation':
            return self.handle_confirmation(user_input)
        
    def handle_greeting(self, user_input):
        """Handle initial greeting"""
        self.state = 'ordering'
        return ("Welcome to our restaurant! I'm here to help you place your order.\n"
                "You can:\n"
                "- Ask to see the menu\n"
                "- Order specific items (e.g., 'I'd like a burger')\n"
                "- Ask about dietary options\n"
                "What would you like today?")
    
    def handle_ordering(self, user_input):
        """Handle order placement"""
        
        # Check for menu request
        if 'menu' in user_input or 'show' in user_input:
            return self.show_menu()
        
        # Check for category request
        if 'appetizer' in user_input:
            return self.show_category('appetizer')
        elif 'main' in user_input or 'entree' in user_input:
            return self.show_category('main')
        elif 'drink' in user_input or 'beverage' in user_input:
            return self.show_category('beverage')
        elif 'dessert' in user_input:
            return self.show_category('dessert')
        
        # Check for order completion
        if 'done' in user_input or 'finish' in user_input or 'complete' in user_input:
            return self.finalize_order()
        
        # Try to extract item from input
        item = self.extract_item(user_input)
        if item:
            quantity = self.extract_quantity(user_input)
            self.context['pending_item'] = item
            self.context['pending_quantity'] = quantity
            
            if item.customizations:
                self.state = 'customization'
                return f"Great! Would you like any customizations for your {item.name}?\nAvailable: {', '.join(item.customizations)}\n(Say 'no' or 'none' to skip)"
            else:
                self.order.add_item(item, quantity)
                return f"Added {quantity} x {item.name} to your order. Anything else?"
        
        return "I didn't catch that. Could you please specify what you'd like to order?"
    
    def handle_customization(self, user_input):
        """Handle item customizations"""
        item = self.context.get('pending_item')
        quantity = self.context.get('pending_quantity', 1)
        
        if 'no' in user_input or 'none' in user_input or 'skip' in user_input:
            self.order.add_item(item, quantity)
            self.state = 'ordering'
            return f"Added {quantity} x {item.name} to your order. What else would you like?"
        
        # Extract customizations
        customizations = []
        for custom in item.customizations:
            if custom.lower() in user_input:
                customizations.append(custom)
        
        self.order.add_item(item, quantity, customizations)
        self.state = 'ordering'
        
        response = f"Added {quantity} x {item.name}"
        if customizations:
            response += f" with {', '.join(customizations)}"
        response += " to your order. Anything else?"
        
        return response
    
    def handle_confirmation(self, user_input):
        """Handle order confirmation"""
        if 'yes' in user_input or 'confirm' in user_input:
            summary = self.order.get_summary()
            summary += "\nThank you for your order! It will be ready shortly."
            self.state = 'complete'
            return summary
        elif 'no' in user_input or 'cancel' in user_input:
            self.state = 'ordering'
            return "No problem! What would you like to change?"
        else:
            return "Please confirm your order by saying 'yes' or 'no'."
    
    def extract_item(self, user_input):
        """Extract menu item from user input"""
        for key, item in self.menu.items.items():
            if key in user_input or item.name.lower() in user_input:
                return item
        return None
    
    def extract_quantity(self, user_input):
        """Extract quantity from user input"""
        words = user_input.split()
        for word in words:
            if word.isdigit():
                return int(word)
        return 1
    
    def show_menu(self):
        """Display full menu"""
        menu_text = "\n=== MENU ===\n"
        
        for category in ['appetizer', 'main', 'beverage', 'dessert']:
            items = self.menu.get_category(category)
            menu_text += f"\n{category.upper()}S:\n"
            for item in items:
                menu_text += f"  - {item.name}: ${item.price:.2f}\n"
        
        menu_text += "\nWhat would you like to order?"
        return menu_text
    
    def show_category(self, category):
        """Display items in a category"""
        items = self.menu.get_category(category)
        response = f"\n{category.upper()}S:\n"
        for item in items:
            response += f"  - {item.name}: ${item.price:.2f}\n"
        response += "\nWhat would you like?"
        return response
    
    def finalize_order(self):
        """Finalize and confirm order"""
        if not self.order.items:
            return "Your order is empty. Would you like to add something?"
        
        suggestions = self.knowledge_base.suggest_items(self.order, self.menu)
        
        response = self.order.get_summary()
        
        if suggestions:
            response += "\nSuggestions:\n"
            for suggestion in suggestions:
                response += f"- {suggestion}\n"
            response += "\nWould you like to add anything else, or shall I confirm your order?"
        else:
            response += "\nIs this order correct? (yes/no)"
            self.state = 'confirmation'
        
        return response
    
    def start(self):
        """Start the bot conversation"""
        print("Restaurant Order Bot Started!")
        print("Type 'quit' to exit\n")
        
        print(self.handle_greeting(""))
        
        while self.state != 'complete':
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Thank you for visiting! Goodbye!")
                break
            
            response = self.process_input(user_input)
            print(f"\nBot: {response}")
        
        if self.state == 'complete':
            print("\n" + "="*50)
            print("Order completed successfully!")

if __name__ == "__main__":
    bot = OrderBot()
    bot.start()
