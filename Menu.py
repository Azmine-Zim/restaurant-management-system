"""
Menu Module
Contains Menu class for managing restaurant food items
"""

from Food_item import FoodItem
from enums import FoodCategory

class Menu:
    """Manages the restaurant's menu of food items"""
    
    def __init__(self):
        """Initialize an empty menu"""
        self.__items = []  # List of FoodItems
    
    def add_menu_item(self, item):
        """
        Add a food item to the menu
        
        Args:
            item (FoodItem): The food item to add
            
        Raises:
            ValueError: If item already exists or is invalid
        """
        if not isinstance(item, FoodItem):
            raise ValueError("Item must be a FoodItem instance")
        
        # Check if item already exists
        if self.find_item(item.name):
            raise ValueError(f"Item '{item.name}' already exists in menu")
        
        self.__items.append(item)
        print(f"✓ Added '{item.name}' to menu")
    
    def find_item(self, item_name):
        """
        Find an item by name (case-insensitive)
        
        Args:
            item_name (str): Name of the item to find
            
        Returns:
            FoodItem or None: Found item or None
        """
        if not item_name:
            return None
            
        for item in self.__items:
            if item.name.lower() == item_name.lower():
                return item
        return None
    
    def remove_item(self, item_name):
        """
        Remove an item from the menu
        
        Args:
            item_name (str): Name of the item to remove
            
        Returns:
            bool: True if removed, False if not found
        """
        item = self.find_item(item_name)
        if item:
            self.__items.remove(item)
            print(f"✓ Removed '{item_name}' from menu")
            return True
        else:
            print(f"✗ Item '{item_name}' not found in menu")
            return False
    
    def get_items_by_category(self, category):
        """
        Get all items in a specific category
        
        Args:
            category (FoodCategory): The category to filter by
            
        Returns:
            list: List of FoodItems in the category
        """
        return [item for item in self.__items if item.category == category]
    
    def get_available_items(self):
        """Get all available items"""
        return [item for item in self.__items if item.is_available]
    
    def search_items(self, keyword):
        """
        Search items by keyword in name or description
        
        Args:
            keyword (str): Search keyword
            
        Returns:
            list: Matching items
        """
        keyword_lower = keyword.lower()
        return [item for item in self.__items 
                if keyword_lower in item.name.lower() 
                or keyword_lower in item.description.lower()]
    
    def show_menu(self):
        """Display the entire menu in a formatted way"""
        if not self.__items:
            print("\n📋 Menu is empty\n")
            return
        
        print("\n" + "="*80)
        print("🍽️  RESTAURANT MENU")
        print("="*80)
        
        # Group by category
        categories = {}
        for item in self.__items:
            cat = item.category.value
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(item)
        
        # Display by category
        for category, items in sorted(categories.items()):
            print(f"\n📌 {category.upper()}")
            print("-"*80)
            print(f"{'Item':<30} {'Price':<10} {'Qty':<8} {'Status':<15}")
            print("-"*80)
            
            for item in sorted(items, key=lambda x: x.name):
                status = "✓ Available" if item.is_available else "✗ Unavailable"
                print(f"{item.name:<30} ${item.price:<9.2f} {item.quantity:<8} {status:<15}")
        
        print("="*80 + "\n")
    
    def get_total_items_count(self):
        """Get total number of items in menu"""
        return len(self.__items)
    
    def get_menu_statistics(self):
        """Get menu statistics"""
        total = len(self.__items)
        available = len(self.get_available_items())
        
        print("\n" + "="*50)
        print("📊 MENU STATISTICS")
        print("="*50)
        print(f"Total Items: {total}")
        print(f"Available Items: {available}")
        print(f"Unavailable Items: {total - available}")
        
        # Category breakdown
        categories = {}
        for item in self.__items:
            cat = item.category.value
            categories[cat] = categories.get(cat, 0) + 1
        
        print("\nItems by Category:")
        for cat, count in sorted(categories.items()):
            print(f"  {cat}: {count}")
        print("="*50 + "\n")
    
    def __len__(self):
        """Return number of items in menu"""
        return len(self.__items)
    
    def __str__(self):
        """String representation"""
        return f"Menu with {len(self.__items)} items"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Menu(items={len(self.__items)})"
