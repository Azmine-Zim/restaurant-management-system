"""
User Module
Contains User hierarchy: Customer, Admin, and Employee classes
"""

from abc import ABC, abstractmethod
import re
from Orders import Order
from enums import PaymentMethod

class User(ABC):
    """Abstract base class for all user types"""
    
    def __init__(self, name, phone, email, address):
        """
        Initialize a user
        
        Args:
            name (str): User's name
            phone (str): User's phone number
            email (str): User's email
            address (str): User's address
            
        Raises:
            ValueError: If any required field is empty or invalid
        """
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
        if not email or not self._validate_email(email):
            raise ValueError("Invalid email address")
        if not phone or not phone.strip():
            raise ValueError("Phone number cannot be empty")
        if not address or not address.strip():
            raise ValueError("Address cannot be empty")
            
        self._name = name.strip()
        self._phone = phone.strip()
        self._email = email.strip().lower()
        self._address = address.strip()
    
    @staticmethod
    def _validate_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @property
    def name(self):
        return self._name
    
    @property
    def phone(self):
        return self._phone
    
    @property
    def email(self):
        return self._email
    
    @property
    def address(self):
        return self._address
    
    @abstractmethod
    def get_role(self):
        """Return the role of the user"""
        pass
    
    def __str__(self):
        return f"{self.name} ({self.get_role()}) - {self.email}"
    
    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name}, email={self.email})"


class Customer(User):
    """Represents a customer who can place orders"""
    
    def __init__(self, name, phone, email, address):
        """Initialize a customer with order tracking"""
        super().__init__(name, phone, email, address)
        self.__cart = Order()
        self.__order_history = []
    
    def get_role(self):
        """Return customer role"""
        return "Customer"
    
    @property
    def cart(self):
        """Get current cart"""
        return self.__cart
    
    @property
    def order_history(self):
        """Get order history (read-only)"""
        return self.__order_history.copy()
    
    def view_menu(self, restaurant):
        """
        View restaurant menu
        
        Args:
            restaurant: Restaurant object
        """
        restaurant.menu.show_menu()
    
    def add_to_cart(self, restaurant, item_name, quantity):
        """
        Add item to cart
        
        Args:
            restaurant: Restaurant object
            item_name (str): Name of the item
            quantity (int): Quantity to add
            
        Raises:
            ValueError: If quantity invalid or item not found
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
            
        item = restaurant.menu.find_item(item_name)
        if not item:
            raise ValueError(f"Item '{item_name}' not found in menu")
        
        if not item.is_available:
            raise ValueError(f"Item '{item_name}' is not available")
            
        if quantity > item.quantity:
            raise ValueError(f"Only {item.quantity} units available for '{item_name}'")
        
        self.__cart.add_item(item, quantity)
        print(f"✓ Added {quantity}x {item.name} to cart")
    
    def remove_from_cart(self, item_name, restaurant):
        """Remove item from cart"""
        item = restaurant.menu.find_item(item_name)
        if item and self.__cart.remove_item(item):
            print(f"✓ Removed {item.name} from cart")
            return True
        print(f"✗ Item not found in cart")
        return False
    
    def view_cart(self):
        """Display current cart"""
        if self.__cart.is_empty():
            print("\n🛒 Your cart is empty\n")
            return
            
        print("\n" + "="*50)
        print("🛒 YOUR CART")
        print("="*50)
        print(f"{'Item':<25} {'Price':<10} {'Qty':<8} {'Subtotal':<10}")
        print("-"*50)
        
        for item, quantity in self.__cart.items.items():
            subtotal = item.price * quantity
            print(f"{item.name:<25} ${item.price:<9.2f} {quantity:<8} ${subtotal:<9.2f}")
        
        print("-"*50)
        print(f"{'TOTAL':<44} ${self.__cart.total_price:.2f}")
        print("="*50 + "\n")
    
    def pay_bill(self, payment_method=PaymentMethod.CASH):
        """
        Pay for the current cart
        
        Args:
            payment_method (PaymentMethod): Method of payment
            
        Returns:
            bool: True if payment successful
            
        Raises:
            ValueError: If cart is empty
        """
        if self.__cart.is_empty():
            raise ValueError("Cart is empty. Add items before paying.")
        
        try:
            self.__cart.process_payment(payment_method)
            self.__order_history.append(self.__cart)
            
            print("\n" + "="*50)
            print("✓ PAYMENT SUCCESSFUL")
            print("="*50)
            print(f"Order ID: #{self.__cart.order_id}")
            print(f"Total Paid: ${self.__cart.total_price:.2f}")
            print(f"Payment Method: {payment_method.value}")
            print("Thank you for your order!")
            print("="*50 + "\n")
            
            # Create new cart for next order
            self.__cart = Order()
            return True
        except Exception as e:
            print(f"✗ Payment failed: {str(e)}")
            return False
    
    def view_order_history(self):
        """Display order history"""
        if not self.__order_history:
            print("\n📋 No order history found\n")
            return
        
        print("\n" + "="*50)
        print("📋 ORDER HISTORY")
        print("="*50)
        
        for order in self.__order_history:
            print(f"\nOrder #{order.order_id} - {order.status.value}")
            print(f"Date: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Total: ${order.total_price:.2f}")
            print(f"Items: {order.total_items}")
            print("-"*50)
        print()


class Admin(User):
    """Represents an admin who manages the restaurant"""
    
    def __init__(self, name, phone, email, address):
        super().__init__(name, phone, email, address)
    
    def get_role(self):
        """Return admin role"""
        return "Admin"
    
    def add_employee(self, restaurant, employee):
        """
        Add employee to restaurant
        
        Args:
            restaurant: Restaurant object
            employee (Employee): Employee to add
        """
        if not isinstance(employee, Employee):
            raise ValueError("Must provide an Employee object")
        restaurant.add_employee(employee)
    
    def view_employee(self, restaurant):
        """View all employees"""
        restaurant.view_employee()
    
    def add_new_item(self, restaurant, item):
        """
        Add new menu item
        
        Args:
            restaurant: Restaurant object
            item (FoodItem): Item to add
        """
        restaurant.menu.add_menu_item(item)
    
    def remove_item(self, restaurant, item_name):
        """Remove menu item"""
        restaurant.menu.remove_item(item_name)
    
    def view_menu(self, restaurant):
        """View restaurant menu"""
        restaurant.menu.show_menu()
    
    def update_item_price(self, restaurant, item_name, new_price):
        """Update item price"""
        item = restaurant.menu.find_item(item_name)
        if item:
            item.price = new_price
            print(f"✓ Updated {item_name} price to ${new_price:.2f}")
        else:
            print(f"✗ Item '{item_name}' not found")
    
    def update_item_quantity(self, restaurant, item_name, new_quantity):
        """Update item quantity"""
        item = restaurant.menu.find_item(item_name)
        if item:
            item.quantity = new_quantity
            print(f"✓ Updated {item_name} quantity to {new_quantity}")
        else:
            print(f"✗ Item '{item_name}' not found")


class Employee(User):
    """Represents a restaurant employee"""
    
    def __init__(self, name, phone, email, address, age, designation, salary):
        """
        Initialize an employee
        
        Args:
            age (int): Employee age
            designation (str): Job designation
            salary (float): Salary amount
        """
        super().__init__(name, phone, email, address)
        
        if int(age) < 18:
            raise ValueError("Employee must be at least 18 years old")
        if float(salary) < 0:
            raise ValueError("Salary cannot be negative")
        if not designation or not designation.strip():
            raise ValueError("Designation cannot be empty")
        
        self._age = int(age)
        self._designation = designation.strip()
        self._salary = float(salary)
    
    def get_role(self):
        """Return employee role"""
        return f"Employee ({self._designation})"
    
    @property
    def age(self):
        return self._age
    
    @property
    def designation(self):
        return self._designation
    
    @property
    def salary(self):
        return self._salary
    
    def __str__(self):
        return f"{self.name} - {self._designation} (${self._salary:.2f}/month)"

