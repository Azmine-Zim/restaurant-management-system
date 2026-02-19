"""
Restaurant Module
Contains Restaurant class for managing the entire restaurant system
"""

import json
import os
from Menu import Menu
from Food_item import FoodItem
from enums import FoodCategory

class Restaurant:
    """Main restaurant class managing employees, menu, and data persistence"""
    
    def __init__(self, name):
        """
        Initialize restaurant
        
        Args:
            name (str): Name of the restaurant
        """
        if not name or not name.strip():
            raise ValueError("Restaurant name cannot be empty")
            
        self.__name = name.strip()
        self.__employees = []  # List of Employee objects
        self.__menu = Menu()
        self.__data_file = "restaurant_data.json"
        
        # Try to load existing data
        self.load_data()
    
    @property
    def name(self):
        """Get restaurant name"""
        return self.__name
    
    @property
    def menu(self):
        """Get menu object"""
        return self.__menu
    
    @property
    def employees(self):
        """Get list of employees (read-only)"""
        return self.__employees.copy()
    
    def add_employee(self, employee):
        """
        Add an employee to the restaurant
        
        Args:
            employee (Employee): Employee object to add
        """
        from User import Employee  # Import here to avoid circular import
        
        if not isinstance(employee, Employee):
            raise ValueError("Must provide an Employee object")
        
        # Check if employee already exists (by email)
        for emp in self.__employees:
            if emp.email == employee.email:
                raise ValueError(f"Employee with email {employee.email} already exists")
        
        self.__employees.append(employee)
        print(f"✓ Employee '{employee.name}' added successfully")
        self.save_data()
    
    def remove_employee(self, email):
        """
        Remove an employee by email
        
        Args:
            email (str): Email of employee to remove
            
        Returns:
            bool: True if removed, False if not found
        """
        for emp in self.__employees:
            if emp.email.lower() == email.lower():
                self.__employees.remove(emp)
                print(f"✓ Employee '{emp.name}' removed")
                self.save_data()
                return True
        
        print(f"✗ Employee with email '{email}' not found")
        return False
    
    def view_employee(self):
        """Display all employees"""
        if not self.__employees:
            print("\n👥 No employees found\n")
            return
        
        print("\n" + "="*80)
        print("👥 EMPLOYEE LIST")
        print("="*80)
        print(f"{'Name':<20} {'Email':<25} {'Phone':<15} {'Designation':<15}")
        print("-"*80)
        
        for emp in sorted(self.__employees, key=lambda x: x.name):
            print(f"{emp.name:<20} {emp.email:<25} {emp.phone:<15} {emp.designation:<15}")
        
        print("="*80 + "\n")
    
    def save_data(self):
        """Save menu data to JSON file"""
        try:
            data = {
                "restaurant_name": self.__name,
                "menu_items": []
            }
            
            # Save menu items
            for item in self.menu._Menu__items:  # Access private attribute
                data["menu_items"].append({
                    "name": item.name,
                    "price": item.price,
                    "quantity": item.quantity,
                    "category": item.category.value,
                    "description": item.description
                })
            
            with open(self.__data_file, 'w') as f:
                json.dump(data, f, indent=4)
            
        except Exception as e:
            print(f"Warning: Could not save data: {str(e)}")
    
    def load_data(self):
        """Load menu data from JSON file"""
        if not os.path.exists(self.__data_file):
            # Create some default menu items if no data file exists
            self._create_default_menu()
            return
        
        try:
            with open(self.__data_file, 'r') as f:
                data = json.load(f)
            
            # Load menu items
            for item_data in data.get("menu_items", []):
                try:
                    # Convert category string to enum
                    category = None
                    for cat in FoodCategory:
                        if cat.value == item_data.get("category", ""):
                            category = cat
                            break
                    
                    if category is None:
                        category = FoodCategory.MAIN_COURSE
                    
                    item = FoodItem(
                        name=item_data["name"],
                        price=item_data["price"],
                        quantity=item_data["quantity"],
                        category=category,
                        description=item_data.get("description", "")
                    )
                    self.__menu.add_menu_item(item)
                except Exception as e:
                    print(f"Warning: Could not load item {item_data.get('name', 'unknown')}: {str(e)}")
            
            print(f"✓ Loaded {len(self.__menu._Menu__items)} items from database")
            
        except Exception as e:
            print(f"Warning: Could not load data: {str(e)}")
            self._create_default_menu()
    
    def _create_default_menu(self):
        """Create some default menu items"""
        try:
            default_items = [
                FoodItem("Burger", 8.99, 50, FoodCategory.FAST_FOOD, "Delicious beef burger"),
                FoodItem("Pizza", 12.99, 30, FoodCategory.FAST_FOOD, "Cheese pizza"),
                FoodItem("Pasta", 10.99, 25, FoodCategory.MAIN_COURSE, "Italian pasta"),
                FoodItem("Caesar Salad", 7.99, 20, FoodCategory.SALAD, "Fresh salad"),
                FoodItem("Coke", 2.99, 100, FoodCategory.BEVERAGE, "Soft drink"),
                FoodItem("Ice Cream", 4.99, 40, FoodCategory.DESSERT, "Vanilla ice cream"),
            ]
            
            for item in default_items:
                try:
                    self.__menu.add_menu_item(item)
                except:
                    pass  # Item might already exist
            
            self.save_data()
            
        except Exception as e:
            print(f"Warning: Could not create default menu: {str(e)}")
    
    def get_statistics(self):
        """Display restaurant statistics"""
        print("\n" + "="*50)
        print(f"📊 {self.name.upper()} - STATISTICS")
        print("="*50)
        print(f"Total Employees: {len(self.__employees)}")
        print(f"Menu Items: {len(self.__menu)}")
        print("="*50 + "\n")
    
    def __str__(self):
        """String representation"""
        return f"{self.name} - {len(self.__menu)} items, {len(self.__employees)} employees"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Restaurant(name={self.name})"
