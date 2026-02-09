"""
Test script for Restaurant Order Taking Bot
"""

from restaurant_bot import OrderBot, MenuItem, Order, RestaurantMenu, KnowledgeBase

def test_menu():
    """Test menu functionality"""
    print("Testing Menu...")
    menu = RestaurantMenu()
    
    # Test item retrieval
    burger = menu.get_item('burger')
    assert burger is not None
    assert burger.name == 'Classic Burger'
    assert burger.price == 12.99
    
    # Test category filtering
    appetizers = menu.get_category('appetizer')
    assert len(appetizers) > 0
    
    # Test search
    results = menu.search_item('burger')
    assert len(results) > 0
    
    print("✓ Menu tests passed")

def test_order():
    """Test order functionality"""
    print("Testing Order...")
    menu = RestaurantMenu()
    order = Order()
    
    # Test adding items
    burger = menu.get_item('burger')
    order.add_item(burger, 2)
    
    coke = menu.get_item('coke')
    order.add_item(coke, 1)
    
    assert len(order.items) == 2
    
    # Test total calculation
    total = order.get_total()
    expected = (12.99 * 2) + 2.99
    assert abs(total - expected) < 0.01
    
    # Test summary
    summary = order.get_summary()
    assert 'Classic Burger' in summary
    assert 'Coca Cola' in summary
    
    print("✓ Order tests passed")

def test_knowledge_base():
    """Test knowledge base rules"""
    print("Testing Knowledge Base...")
    kb = KnowledgeBase()
    menu = RestaurantMenu()
    order = Order()
    
    # Test empty order validation
    rules = kb.validate_order(order)
    assert len(rules) > 0
    assert any('empty' in rule.lower() for rule in rules)
    
    # Test suggestions
    burger = menu.get_item('burger')
    order.add_item(burger, 1)
    
    suggestions = kb.suggest_items(order, menu)
    assert len(suggestions) > 0
    
    print("✓ Knowledge Base tests passed")

def test_bot_flow():
    """Test bot conversation flow"""
    print("Testing Bot Flow...")
    bot = OrderBot()
    
    # Test greeting
    assert bot.state == 'greeting'
    response = bot.handle_greeting("")
    assert 'Welcome' in response
    assert bot.state == 'ordering'
    
    # Test menu display
    response = bot.process_input("show menu")
    assert 'MENU' in response
    assert 'APPETIZERS' in response
    
    # Test ordering
    response = bot.process_input("I'd like a burger")
    assert 'burger' in response.lower() or 'Burger' in response
    
    print("✓ Bot flow tests passed")

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*50)
    print("Running Restaurant Order Bot Tests")
    print("="*50 + "\n")
    
    try:
        test_menu()
        test_order()
        test_knowledge_base()
        test_bot_flow()
        
        print("\n" + "="*50)
        print("✓ All tests passed successfully!")
        print("="*50 + "\n")
        
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
    except Exception as e:
        print(f"\n✗ Error during testing: {e}")

if __name__ == "__main__":
    run_all_tests()
