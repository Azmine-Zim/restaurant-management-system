"""
Food Item Module
Contains FoodItem class representing a menu item in the restaurant
"""

from enums import FoodCategory

class FoodItem:
    """Represents a food item in the restaurant menu"""
    
    def __init__(self, name, price, quantity, category=FoodCategory.MAIN_COURSE, description=""):
        """
        Initialize a food item
        
        Args:
            name (str): Name of the food item
            price (float): Price of the item
            quantity (int): Available quantity
            category (FoodCategory): Category of the food item
            description (str): Description of the item
            
        Raises:
            ValueError: If price is negative or quantity is negative
        """
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
            
        self.__name = name.strip()
        self.__price = float(price)
        self.__quantity = int(quantity)
        self.__category = category if isinstance(category, FoodCategory) else FoodCategory.MAIN_COURSE
        self.__description = description
        self.__is_available = True
    
    # Getters and Setters for encapsulation
    @property
    def name(self):
        """Get the name of the food item"""
        return self.__name
    
    @property
    def price(self):
        """Get the price of the food item"""
        return self.__price
    
    @price.setter
    def price(self, value):
        """Set the price with validation"""
        if value < 0:
            raise ValueError("Price cannot be negative")
        self.__price = float(value)
    
    @property
    def quantity(self):
        """Get available quantity"""
        return self.__quantity
    
    @quantity.setter
    def quantity(self, value):
        """Set quantity with validation"""
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self.__quantity = int(value)
    
    @property
    def category(self):
        """Get the category of the food item"""
        return self.__category
    
    @property
    def description(self):
        """Get the description of the food item"""
        return self.__description
    
    @property
    def is_available(self):
        """Check if item is available"""
        return self.__is_available and self.__quantity > 0
    
    def update_quantity(self, amount):
        """
        Update quantity by adding or subtracting
        
        Args:
            amount (int): Amount to add (positive) or subtract (negative)
            
        Raises:
            ValueError: If resulting quantity would be negative
        """
        new_quantity = self.__quantity + amount
        if new_quantity < 0:
            raise ValueError("Insufficient quantity")
        self.__quantity = new_quantity
    
    def set_availability(self, available):
        """Set availability status"""
        self.__is_available = bool(available)
    
    def __str__(self):
        """String representation of the food item"""
        status = "Available" if self.is_available else "Not Available"
        return f"{self.name} - ${self.price:.2f} ({self.category.value}) - Qty: {self.quantity} [{status}]"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"FoodItem(name={self.name}, price={self.price}, quantity={self.quantity}, category={self.category.value})"
    
    def __eq__(self, other):
        """Check equality based on name"""
        if isinstance(other, FoodItem):
            return self.name.lower() == other.name.lower()
        return False
    
    def __hash__(self):
        """Make FoodItem hashable for use in dictionaries"""
        return hash(self.name.lower())