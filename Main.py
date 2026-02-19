"""
Restaurant Management System
Main module for running the restaurant application

This system demonstrates Object-Oriented Programming principles including:
- Inheritance (User -> Customer, Admin, Employee)
- Encapsulation (private attributes with property decorators)
- Abstraction (ABC for User class)
- Polymorphism (different user roles with different behaviors)
"""

from Food_item import FoodItem
from Menu import Menu
from Orders import Order
from Restaurent import Restaurant
from User import Customer, Admin, Employee
from enums import FoodCategory, PaymentMethod

# Initialize restaurant
mamar_restaurant = Restaurant('Mamar Restaurant')

def get_input(prompt, input_type=str, allow_empty=False):
    """
    Get validated input from user
    
    Args:
        prompt (str): Input prompt
        input_type (type): Expected type (str, int, float)
        allow_empty (bool): Whether to allow empty input
        
    Returns:
        Validated input value
    """
    while True:
        try:
            value = input(prompt).strip()
            
            if not value and not allow_empty:
                print("❌ Input cannot be empty. Please try again.")
                continue
            
            if input_type == int:
                return int(value)
            elif input_type == float:
                return float(value)
            else:
                return value
        except ValueError:
            print(f"❌ Invalid input. Please enter a valid {input_type.__name__}.")
        except KeyboardInterrupt:
            print("\n\n⚠️  Operation cancelled by user.")
            return None

def customer_menu():
    """Customer interface for ordering food"""
    print("\n" + "="*50)
    print("🍽️  CUSTOMER REGISTRATION")
    print("="*50)
    
    try:
        name = get_input('Enter Your Name: ')
        if not name:
            return
        
        email = get_input('Enter Your Email: ')
        if not email:
            return
            
        phone = get_input('Enter Your Phone: ')
        if not phone:
            return
            
        address = get_input('Enter Your Address: ')
        if not address:
            return
        
        customer = Customer(name=name, email=email, phone=phone, address=address)
        print(f"\n✓ Welcome, {customer.name}!\n")
        
    except ValueError as e:
        print(f"❌ Registration failed: {str(e)}")
        return
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")
        return

    while True:
        try:
            print("\n" + "="*50)
            print(f"👤 CUSTOMER MENU - {customer.name}")
            print("="*50)
            print('1. 📋 View Menu')
            print('2. 🛒 Add Item to Cart')
            print('3. 👁️  View Cart')
            print('4. ➖ Remove Item from Cart')
            print('5. 💳 Pay Bill')
            print('6. 📜 View Order History')
            print('7. 🔍 Search Menu')
            print('8. 🚪 Exit')
            print("="*50)
            
            choice = get_input("Enter Your Choice (1-8): ", int)
            if choice is None:
                continue
            
            if choice == 1:
                customer.view_menu(mamar_restaurant)
                
            elif choice == 2:
                item_name = get_input('Enter Item Name: ')
                if not item_name:
                    continue
                    
                item_quantity = get_input('Enter Quantity: ', int)
                if item_quantity is None:
                    continue
                    
                try:
                    customer.add_to_cart(mamar_restaurant, item_name, item_quantity)
                except ValueError as e:
                    print(f"❌ {str(e)}")
                    
            elif choice == 3:
                customer.view_cart()
                
            elif choice == 4:
                item_name = get_input('Enter Item Name to Remove: ')
                if item_name:
                    customer.remove_from_cart(item_name, mamar_restaurant)
                    
            elif choice == 5:
                if customer.cart.is_empty():
                    print("\n❌ Your cart is empty! Add items before paying.\n")
                    continue
                
                print("\n💳 Select Payment Method:")
                print("1. Cash")
                print("2. Credit Card")
                print("3. Debit Card")
                print("4. Mobile Payment")
                print("5. UPI")
                
                payment_choice = get_input("Enter choice (1-5): ", int)
                if payment_choice is None:
                    continue
                
                payment_methods = {
                    1: PaymentMethod.CASH,
                    2: PaymentMethod.CREDIT_CARD,
                    3: PaymentMethod.DEBIT_CARD,
                    4: PaymentMethod.MOBILE_PAYMENT,
                    5: PaymentMethod.UPI
                }
                
                payment_method = payment_methods.get(payment_choice, PaymentMethod.CASH)
                
                try:
                    customer.pay_bill(payment_method)
                    # Update menu quantities after successful payment
                    mamar_restaurant.save_data()
                except ValueError as e:
                    print(f"❌ {str(e)}")
                    
            elif choice == 6:
                customer.view_order_history()
                
            elif choice == 7:
                keyword = get_input('Enter search keyword: ')
                if keyword:
                    results = mamar_restaurant.menu.search_items(keyword)
                    if results:
                        print(f"\n🔍 Found {len(results)} item(s):")
                        for item in results:
                            print(f"  • {item}")
                    else:
                        print("\n❌ No items found.")
                        
            elif choice == 8:
                print(f"\n👋 Thank you for visiting {mamar_restaurant.name}!\n")
                break
                
            else:
                print('❌ Invalid choice. Please enter a number between 1 and 8.')
                
        except Exception as e:
            print(f"❌ An error occurred: {str(e)}")

def admin_menu():
    """Admin interface for managing restaurant"""
    print("\n" + "="*50)
    print("🔐 ADMIN LOGIN")
    print("="*50)
    
    try:
        name = get_input('Enter Your Name: ')
        if not name:
            return
            
        email = get_input('Enter Your Email: ')
        if not email:
            return
            
        phone = get_input('Enter Your Phone: ')
        if not phone:
            return
            
        address = get_input('Enter Your Address: ')
        if not address:
            return
        
        admin = Admin(name=name, email=email, phone=phone, address=address)
        print(f"\n✓ Welcome, Admin {admin.name}!\n")
        
    except ValueError as e:
        print(f"❌ Login failed: {str(e)}")
        return
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")
        return

    while True:
        try:
            print("\n" + "="*50)
            print(f"⚙️  ADMIN MENU - {admin.name}")
            print("="*50)
            print('1. ➕ Add New Item')
            print('2. 👷 Add New Employee')
            print('3. 👥 View Employees')
            print('4. 📋 View Menu')
            print('5. ➖ Delete Item')
            print('6. 💲 Update Item Price')
            print('7. 📦 Update Item Quantity')
            print('8. 📊 View Statistics')
            print('9. 🚪 Exit')
            print("="*50)
            
            choice = get_input("Enter Your Choice (1-9): ", int)
            if choice is None:
                continue
            
            if choice == 1:
                try:
                    item_name = get_input('Enter Item Name: ')
                    if not item_name:
                        continue
                        
                    item_price = get_input('Enter Item Price: $', float)
                    if item_price is None:
                        continue
                        
                    item_quantity = get_input('Enter Item Quantity: ', int)
                    if item_quantity is None:
                        continue
                    
                    # Select category
                    print("\n📌 Select Category:")
                    categories = list(FoodCategory)
                    for i, cat in enumerate(categories, 1):
                        print(f"{i}. {cat.value}")
                    
                    cat_choice = get_input(f"Enter choice (1-{len(categories)}): ", int)
                    if cat_choice is None or cat_choice < 1 or cat_choice > len(categories):
                        category = FoodCategory.MAIN_COURSE
                    else:
                        category = categories[cat_choice - 1]
                    
                    description = get_input('Enter Description (optional): ', allow_empty=True)
                    
                    item = FoodItem(item_name, item_price, item_quantity, category, description)
                    admin.add_new_item(mamar_restaurant, item)
                    mamar_restaurant.save_data()
                    
                except ValueError as e:
                    print(f"❌ {str(e)}")
                    
            elif choice == 2:
                try:
                    name = get_input('Enter Employee Name: ')
                    if not name:
                        continue
                        
                    phone = get_input('Enter Employee Phone: ')
                    if not phone:
                        continue
                        
                    email = get_input('Enter Employee Email: ')
                    if not email:
                        continue
                        
                    designation = get_input('Enter Employee Designation: ')
                    if not designation:
                        continue
                        
                    age = get_input('Enter Employee Age: ', int)
                    if age is None:
                        continue
                        
                    salary = get_input('Enter Employee Salary: $', float)
                    if salary is None:
                        continue
                        
                    address = get_input('Enter Employee Address: ')
                    if not address:
                        continue
                    
                    employee = Employee(name, phone, email, address, age, designation, salary)
                    admin.add_employee(mamar_restaurant, employee)
                    
                except ValueError as e:
                    print(f"❌ {str(e)}")
                    
            elif choice == 3:
                admin.view_employee(mamar_restaurant)
                
            elif choice == 4:
                admin.view_menu(mamar_restaurant)
                
            elif choice == 5:
                item_name = get_input("Enter Item Name to Delete: ")
                if item_name:
                    admin.remove_item(mamar_restaurant, item_name)
                    mamar_restaurant.save_data()
                    
            elif choice == 6:
                item_name = get_input("Enter Item Name: ")
                if not item_name:
                    continue
                    
                new_price = get_input("Enter New Price: $", float)
                if new_price is not None:
                    try:
                        admin.update_item_price(mamar_restaurant, item_name, new_price)
                        mamar_restaurant.save_data()
                    except ValueError as e:
                        print(f"❌ {str(e)}")
                        
            elif choice == 7:
                item_name = get_input("Enter Item Name: ")
                if not item_name:
                    continue
                    
                new_quantity = get_input("Enter New Quantity: ", int)
                if new_quantity is not None:
                    try:
                        admin.update_item_quantity(mamar_restaurant, item_name, new_quantity)
                        mamar_restaurant.save_data()
                    except ValueError as e:
                        print(f"❌ {str(e)}")
                        
            elif choice == 8:
                mamar_restaurant.get_statistics()
                mamar_restaurant.menu.get_menu_statistics()
                
            elif choice == 9:
                print(f"\n👋 Goodbye, Admin {admin.name}!\n")
                break
                
            else:
                print('❌ Invalid choice. Please enter a number between 1 and 9.')
                
        except Exception as e:
            print(f"❌ An error occurred: {str(e)}")

def main():
    """Main application loop"""
    print("\n" + "="*60)
    print("🍽️  WELCOME TO " + mamar_restaurant.name.upper() + " 🍽️")
    print("="*60)
    print("   A Modern Restaurant Management System")
    print("   Demonstrating OOP Principles in Python")
    print("="*60 + "\n")
    
    while True:
        try:
            print("\n" + "="*50)
            print('👤 MAIN MENU')
            print("="*50)
            print('1. 🍕 Customer Portal')
            print('2. ⚙️  Admin Portal')
            print('3. ℹ️  About System')
            print('4. 🚪 Exit')
            print("="*50)
            
            choice = get_input('Enter Your Choice (1-4): ', int)
            if choice is None:
                continue
            
            if choice == 1:
                customer_menu()
            elif choice == 2:
                admin_menu()
            elif choice == 3:
                print("\n" + "="*60)
                print("ℹ️  ABOUT THIS SYSTEM")
                print("="*60)
                print("Restaurant Management System - OOP Project")
                print("\nFeatures:")
                print("  • Customer ordering with cart management")
                print("  • Admin panel for menu and employee management")
                print("  • Data persistence using JSON")
                print("  • Order history tracking")
                print("  • Multiple payment methods")
                print("  • Input validation and error handling")
                print("\nOOP Principles Demonstrated:")
                print("  • Inheritance: User → Customer/Admin/Employee")
                print("  • Encapsulation: Private attributes with properties")
                print("  • Abstraction: Abstract User base class")
                print("  • Polymorphism: Different behaviors for user types")
                print("="*60 + "\n")
            elif choice == 4:
                print("\n" + "="*60)
                print(f"   Thank you for using {mamar_restaurant.name}!")
                print("   Have a great day! 👋")
                print("="*60 + "\n")
                break
            else:
                print('❌ Invalid choice. Please enter a number between 1 and 4.')
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Program interrupted by user.")
            print(f"Thank you for using {mamar_restaurant.name}! 👋\n")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()

