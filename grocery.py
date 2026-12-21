
from collections import deque

# Hash Map and Set
products = {}
product_codes = set()

# Queue for customer orders (FIFO)
orders = deque()

# Stack for browsing history (LIFO)
history = []

# Linked List Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Linked List
head = None

def add_to_linked_list(name):
    global head
    new_node = Node(name)

    if head is None:
        head = new_node
    else:
        temp = head
        while temp.next:
            temp = temp.next
        temp.next = new_node

def display_linked_list():
    temp = head
    print("Product Sequence:")
    while temp:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("None")

# Category Tree
categories = {
    "Grocery": {
        "Drinks": ["Milk", "Juice"],
        "Food": ["Rice", "Wheat"],
        "Snacks": ["Biscuits", "Chips"]
    }
}

def display_tree(tree, level=0):
    for key, value in tree.items():
        print("  " * level + key)
        if isinstance(value, dict):
            display_tree(value, level + 1)
        else:
            for item in value:
                print("  " * (level + 1) + item)

# Add Product
def add_product():
    code = input("Enter product code: ")

    if code in product_codes:
        print("Duplicate product code not allowed!")
        return

    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    products[code] = {
        "name": name,
        "quantity": quantity
    }

    product_codes.add(code)
    add_to_linked_list(name)

    print("Product added successfully!")

# Search Product
def search_product():
    code = input("Enter product code: ")

    if code in products:
        print("Product:", products[code]["name"])
        print("Quantity:", products[code]["quantity"])

        history.append(code)
    else:
        print("Product not found!")

# Add Order (Queue)
def add_order():
    code = input("Enter product code for order: ")

    if code in products:
        orders.append(code)
        print("Order added successfully!")
    else:
        print("Product not found!")

# Process Order (FIFO)
def process_order():
    if orders:
        code = orders.popleft()

        if products[code]["quantity"] > 0:
            products[code]["quantity"] -= 1
            print("Processed order:", products[code]["name"])
        else:
            print("Product is out of stock!")
    else:
        print("No orders available!")

# Previous Product (Stack)
def previous_product():
    if history:
        code = history.pop()
        print("Previous product:", products[code]["name"])
    else:
        print("Browsing history is empty!")

# Main Menu
while True:
    print("\n===== GROCERY SHOP SYSTEM =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Add Customer Order")
    print("4. Process Order")
    print("5. Previous Product")
    print("6. Display Linked List")
    print("7. Display Category Tree")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        search_product()

    elif choice == "3":
        add_order()

    elif choice == "4":
        process_order()

    elif choice == "5":
        previous_product()

    elif choice == "6":
        display_linked_list()

    elif choice == "7":
        display_tree(categories)

    elif choice == "8":
        print("Thank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice! Try again.")
