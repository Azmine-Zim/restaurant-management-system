"""
Enums for the Restaurant Management System
Provides type-safe constants for order status, payment methods, and food categories
"""

from enum import Enum

class OrderStatus(Enum):
    """Enum for tracking order status throughout its lifecycle"""
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    PREPARING = "Preparing"
    READY = "Ready"
    DELIVERED = "Delivered"
    CANCELLED = "Cancelled"

class PaymentMethod(Enum):
    """Enum for available payment methods"""
    CASH = "Cash"
    CREDIT_CARD = "Credit Card"
    DEBIT_CARD = "Debit Card"
    MOBILE_PAYMENT = "Mobile Payment"
    UPI = "UPI"

class FoodCategory(Enum):
    """Enum for food item categories"""
    APPETIZER = "Appetizer"
    MAIN_COURSE = "Main Course"
    DESSERT = "Dessert"
    BEVERAGE = "Beverage"
    SOUP = "Soup"
    SALAD = "Salad"
    FAST_FOOD = "Fast Food"
    VEGETARIAN = "Vegetarian"
    NON_VEGETARIAN = "Non-Vegetarian"
