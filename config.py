"""
Configuration file for Restaurant Order Taking Bot
Customize menu items, prices, and bot behavior here
"""

# Restaurant Information
RESTAURANT_NAME = "Delicious Bites Restaurant"
WELCOME_MESSAGE = "Welcome to our restaurant! I'm here to help you place your order."

# Menu Configuration
MENU_ITEMS = {
    'appetizers': [
        {
            'name': 'Spring Rolls',
            'price': 6.99,
            'customizations': ['vegetarian option', 'extra sauce'],
            'dietary': ['vegetarian']
        },
        {
            'name': 'Chicken Wings',
            'price': 9.99,
            'customizations': ['mild', 'medium', 'hot', 'extra crispy'],
            'dietary': []
        },
        {
            'name': 'Mozzarella Sticks',
            'price': 7.99,
            'customizations': ['marinara sauce', 'ranch dressing'],
            'dietary': ['vegetarian']
        }
    ],
    'mains': [
        {
            'name': 'Classic Burger',
            'price': 12.99,
            'customizations': ['no onions', 'extra cheese', 'well done', 'medium', 'rare'],
            'dietary': []
        },
        {
            'name': 'Margherita Pizza',
            'price': 14.99,
            'customizations': ['extra cheese', 'thin crust', 'thick crust', 'gluten-free'],
            'dietary': ['vegetarian']
        },
        {
            'name': 'Spaghetti Carbonara',
            'price': 13.99,
            'customizations': ['extra parmesan', 'no bacon', 'whole wheat'],
            'dietary': []
        },
        {
            'name': 'Grilled Steak',
            'price': 24.99,
            'customizations': ['rare', 'medium-rare', 'medium', 'well done'],
            'dietary': []
        },
        {
            'name': 'Caesar Salad',
            'price': 10.99,
            'customizations': ['no croutons', 'extra dressing', 'grilled chicken'],
            'dietary': ['vegetarian']
        }
    ],
    'beverages': [
        {
            'name': 'Coca Cola',
            'price': 2.99,
            'customizations': [],
            'dietary': []
        },
        {
            'name': 'Bottled Water',
            'price': 1.99,
            'customizations': [],
            'dietary': []
        },
        {
            'name': 'Coffee',
            'price': 3.49,
            'customizations': ['decaf', 'extra shot'],
            'dietary': []
        },
        {
            'name': 'Fresh Juice',
            'price': 4.99,
            'customizations': ['orange', 'apple', 'cranberry'],
            'dietary': []
        }
    ],
    'desserts': [
        {
            'name': 'Ice Cream',
            'price': 5.99,
            'customizations': ['chocolate', 'vanilla', 'strawberry'],
            'dietary': ['vegetarian']
        },
        {
            'name': 'Chocolate Cake',
            'price': 6.99,
            'customizations': ['extra frosting'],
            'dietary': ['vegetarian']
        }
    ]
}

# Bot Behavior Configuration
BOT_CONFIG = {
    'suggest_beverages': True,
    'suggest_desserts': True,
    'suggest_appetizers': True,
    'min_order_value': 0,  # Minimum order value (0 = no minimum)
    'max_items_per_order': 20,
    'enable_dietary_filtering': True
}

# Response Templates
RESPONSES = {
    'greeting': WELCOME_MESSAGE,
    'item_added': "Added {quantity} x {item_name} to your order.",
    'customization_prompt': "Would you like any customizations for your {item_name}?",
    'order_complete': "Thank you for your order! It will be ready shortly.",
    'invalid_item': "I didn't catch that. Could you please specify what you'd like to order?",
    'empty_order': "Your order is empty. Would you like to add something?",
}
