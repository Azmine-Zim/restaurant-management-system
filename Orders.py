"""
Orders Module
Contains Order class for managing customer orders
"""

from datetime import datetime
from enums import OrderStatus, PaymentMethod

class Order:
    """Represents a customer order with items and payment tracking"""
    
    _order_counter = 1000  # Class variable for generating order IDs
    
    def __init__(self):
        """Initialize an empty order"""
        Order._order_counter += 1
        self.__order_id = Order._order_counter
        self.__items = {}  # {FoodItem: quantity}
        self.__status = OrderStatus.PENDING
        self.__created_at = datetime.now()
        self.__payment_method = None
        self.__is_paid = False
    
    @property
    def order_id(self):
        """Get the order ID"""
        return self.__order_id
    
    @property
    def items(self):
        """Get order items (read-only)"""
        return self.__items.copy()
    
    @property
    def status(self):
        """Get current order status"""
        return self.__status
    
    @property
    def created_at(self):
        """Get order creation time"""
        return self.__created_at
    
    @property
    def is_paid(self):
        """Check if order is paid"""
        return self.__is_paid
    
    def add_item(self, item, quantity=None):
        """
        Add an item to the order
        
        Args:
            item (FoodItem): The food item to add
            quantity (int): Quantity to add (uses item.quantity if None)
        """
        if quantity is None:
            quantity = item.quantity
            
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
            
        if item in self.__items:
            self.__items[item] += quantity
        else:
            self.__items[item] = quantity
    
    def remove_item(self, item):
        """
        Remove an item from the order
        
        Args:
            item (FoodItem): The item to remove
            
        Returns:
            bool: True if item was removed, False if not found
        """
        if item in self.__items:
            del self.__items[item]
            return True
        return False
    
    def update_item_quantity(self, item, quantity):
        """
        Update quantity of an item in the order
        
        Args:
            item (FoodItem): The item to update
            quantity (int): New quantity
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if item in self.__items:
            self.__items[item] = quantity
        else:
            raise ValueError("Item not in order")
    
    @property
    def total_price(self):
        """Calculate total price of the order"""
        return sum(item.price * quantity for item, quantity in self.__items.items())
    
    @property
    def total_items(self):
        """Get total number of items in order"""
        return sum(self.__items.values())
    
    def update_status(self, new_status):
        """
        Update order status
        
        Args:
            new_status (OrderStatus): The new status
        """
        if isinstance(new_status, OrderStatus):
            self.__status = new_status
        else:
            raise ValueError("Status must be an OrderStatus enum")
    
    def process_payment(self, payment_method):
        """
        Process payment for the order
        
        Args:
            payment_method (PaymentMethod): Method of payment
            
        Returns:
            bool: True if payment successful
        """
        if not isinstance(payment_method, PaymentMethod):
            raise ValueError("Invalid payment method")
        
        if len(self.__items) == 0:
            raise ValueError("Cannot pay for empty order")
        
        self.__payment_method = payment_method
        self.__is_paid = True
        self.__status = OrderStatus.CONFIRMED
        return True
    
    def clear(self):
        """Clear all items from the order"""
        self.__items = {}
        self.__status = OrderStatus.PENDING
        self.__is_paid = False
        self.__payment_method = None
    
    def is_empty(self):
        """Check if order has no items"""
        return len(self.__items) == 0
    
    def __str__(self):
        """String representation of the order"""
        items_str = "\n".join([f"  - {item.name} x{qty} @ ${item.price:.2f}" 
                              for item, qty in self.__items.items()])
        return (f"Order #{self.order_id} [{self.status.value}]\n"
                f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
                f"Items:\n{items_str}\n"
                f"Total: ${self.total_price:.2f}\n"
                f"Paid: {'Yes' if self.is_paid else 'No'}")
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Order(id={self.order_id}, items={len(self.__items)}, total=${self.total_price:.2f})"
