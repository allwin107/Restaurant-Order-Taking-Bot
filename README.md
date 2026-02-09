# Restaurant Order Taking Bot

A rule-based expert system for automated restaurant order taking using conversational AI.

## Features

- **Conversational Interface**: Natural language processing for order taking
- **Menu Management**: Complete menu with categories (appetizers, mains, beverages, desserts)
- **Customization Support**: Handle item customizations and special requests
- **Order Validation**: Rule-based validation and suggestions
- **Smart Recommendations**: Suggest complementary items based on current order
- **Order Summary**: Clear order summary with pricing

## System Architecture

### Core Components

1. **MenuItem**: Represents menu items with properties (name, category, price, customizations)
2. **Order**: Manages customer orders and calculates totals
3. **RestaurantMenu**: Menu database with search and category filtering
4. **KnowledgeBase**: Rule-based system for validation and suggestions
5. **OrderBot**: Main conversational interface with state management

## Usage

### Running the Bot

```bash
python restaurant_bot.py
```

### Example Conversation

```
Bot: Welcome to our restaurant! I'm here to help you place your order.
You: I'd like a burger

Bot: Great! Would you like any customizations for your Classic Burger?
Available: no onions, extra cheese, well done, medium, rare
You: extra cheese and medium

Bot: Added 1 x Classic Burger with extra cheese, medium to your order. Anything else?
You: show me beverages

Bot: BEVERAGES:
  - Coca Cola: $2.99
  - Bottled Water: $1.99
  - Coffee: $3.49
  - Fresh Juice: $4.99
You: I'll have a coke

Bot: Added 1 x Coca Cola to your order. Anything else?
You: I'm done

Bot: === ORDER SUMMARY ===
1. Classic Burger x1 - $12.99
   Customizations: extra cheese, medium
2. Coca Cola x1 - $2.99

Total: $15.98
```

## Menu Categories

- **Appetizers**: Spring Rolls, Chicken Wings, Mozzarella Sticks
- **Main Courses**: Burger, Pizza, Pasta, Steak, Salad
- **Beverages**: Coke, Water, Coffee, Juice
- **Desserts**: Ice Cream, Cake

## Rule-Based Features

### Order Validation Rules
- Check for empty orders
- Suggest main course if missing
- Recommend beverages with meals

### Smart Suggestions
- Complementary item recommendations
- Dietary restriction checking
- Upselling opportunities

## Commands

- `show menu` - Display full menu
- `show [category]` - Display specific category (appetizers, mains, beverages, desserts)
- `I'd like [item]` - Order an item
- `[number] [item]` - Order multiple quantities
- `done/finish` - Complete order
- `quit/exit` - Exit the bot

## Future Enhancements

- Payment processing integration
- Delivery time estimation
- Order history tracking
- Multi-language support
- Voice interface integration
- Dietary restriction filtering
- Loyalty program integration
