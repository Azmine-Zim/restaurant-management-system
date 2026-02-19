# 🍽️ Restaurant Management System

A comprehensive Restaurant Management System built with Python, demonstrating core Object-Oriented Programming (OOP) principles. This project was developed as part of my Software Engineering coursework to showcase practical implementation of OOP concepts.

## 📋 Table of Contents

- [Features](#features)
- [OOP Principles Demonstrated](#oop-principles-demonstrated)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### Customer Portal
- 📋 View comprehensive menu with categories
- 🛒 Shopping cart management
- ➕ Add/remove items with quantity control
- 💳 Multiple payment methods (Cash, Credit/Debit Card, UPI, Mobile Payment)
- 📜 Order history tracking
- 🔍 Search functionality for menu items
- ✅ Real-time cart updates and totals

### Admin Portal
- ➕ Add new menu items with categories and descriptions
- 👷 Employee management (add, view, remove)
- 💲 Update item prices and quantities
- ➖ Remove menu items
- 📊 View system statistics
- 💾 Persistent data storage

### System Features
- ✅ Input validation and error handling
- 🔐 Email validation
- 💾 JSON-based data persistence
- 🎯 Type-safe enums for categories, payment methods, and order status
- 📱 Clean, intuitive CLI interface with emojis
- 🔄 Automatic data saving and loading

## 🎯 OOP Principles Demonstrated

### 1. **Inheritance**
- `User` (Abstract Base Class)
  - `Customer` - inherits from User
  - `Admin` - inherits from User
  - `Employee` - inherits from User

### 2. **Encapsulation**
- Private attributes (using `__` prefix)
- Property decorators (`@property`) for controlled access
- Getters and setters with validation
- Examples:
  ```python
  @property
  def price(self):
      return self.__price
  
  @price.setter
  def price(self, value):
      if value < 0:
          raise ValueError("Price cannot be negative")
      self.__price = float(value)
  ```

### 3. **Abstraction**
- Abstract base class (`ABC`) for User
- Abstract method `get_role()` implemented by subclasses
- Hides complex implementation details from users

### 4. **Polymorphism**
- Different user types with specialized behaviors
- Method overriding (e.g., `__str__`, `__repr__`)
- Same interface (`User`) with different implementations

## 🏗️ System Architecture

```
Restaurant Management System
│
├── User (ABC)
│   ├── Customer (view menu, order, pay)
│   ├── Admin (manage menu, employees)
│   └── Employee (restaurant staff)
│
├── Restaurant (main controller)
│   ├── Menu (food items collection)
│   └── Employees (staff collection)
│
├── FoodItem (menu items with categories)
│
├── Order (cart and order tracking)
│
└── Enums
    ├── OrderStatus
    ├── PaymentMethod
    └── FoodCategory
```

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Azmine-Zim/restaurant-management-system.git
   cd restaurant-management-system
   ```

2. **Run the application**
   ```bash
   python Main.py
   ```

No additional dependencies required - uses only Python standard library!

## 📖 Usage

### Running the Application

```bash
python Main.py
```

### Customer Flow
1. Select "Customer Portal" from main menu
2. Enter your details (name, email, phone, address)
3. Browse menu and add items to cart
4. Review cart and proceed to payment
5. Select payment method and complete order
6. View order history

### Admin Flow
1. Select "Admin Portal" from main menu
2. Enter admin credentials
3. Manage menu items (add, update, delete)
4. Manage employees
5. View statistics

### Sample Interaction

```
🍽️  WELCOME TO MAMAR RESTAURANT 🍽️
======================================

👤 MAIN MENU
1. 🍕 Customer Portal
2. ⚙️  Admin Portal
3. ℹ️  About System
4. 🚪 Exit

Enter Your Choice (1-4): 1
```

## 📁 Project Structure

```
Restaurant_Management_System/
│
├── Main.py              # Application entry point
├── Restaurent.py        # Restaurant class with data persistence
├── User.py              # User hierarchy (Customer, Admin, Employee)
├── Food_item.py         # FoodItem class with validation
├── Menu.py              # Menu management
├── Orders.py            # Order and cart management
├── enums.py             # Type-safe enumerations
├── restaurant_data.json # Persistent data storage (auto-generated)
├── README.md            # Project documentation
└── .gitignore           # Git ignore rules
```

## 🛠️ Technologies Used

- **Language**: Python 3.x
- **Design Pattern**: Object-Oriented Programming
- **Data Storage**: JSON
- **Built-in Modules**:
  - `json` - Data persistence
  - `datetime` - Order timestamping
  - `re` - Email validation
  - `abc` - Abstract base classes
  - `enum` - Type-safe enumerations

## 🔮 Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] GUI using Tkinter or PyQt
- [ ] Web interface using Flask/Django
- [ ] Table reservation system
- [ ] Customer reviews and ratings
- [ ] Delivery tracking
- [ ] Revenue and sales analytics
- [ ] Multi-restaurant support
- [ ] Employee scheduling
- [ ] Inventory management with low-stock alerts
- [ ] Report generation (PDF/Excel)
- [ ] Unit tests with pytest

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Practical application of OOP principles
- ✅ Clean code architecture
- ✅ Input validation and error handling
- ✅ Data persistence strategies
- ✅ User interface design
- ✅ Project documentation
- ✅ Code organization and modularity

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/Azmine-Zim/restaurant-management-system/issues).

### How to Contribute

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).



## 🙏 Acknowledgments

- Developed as part of Software Engineering OOP coursework
- Thanks to my instructors and peers for valuable feedback
- Inspired by real-world restaurant management challenges

---

⭐ **If you found this project helpful, please consider giving it a star!** ⭐


