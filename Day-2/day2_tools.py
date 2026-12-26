
# Tool 1: Calculator

def calculator(a, b, operation):
    """Perform basic mathematical calculations."""

    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b
    else:
        return "Error: Invalid operation"


# Tool 2: Fake Order Status

def get_order_status(order_id):
    """Return the status of a sample order."""

    orders = {
        101: "Shipped",
        102: "Processing",
        103: "Delivered"
    }

    if order_id not in orders:
        return f"Error: Order {order_id} not found"

    return orders[order_id]


# Test both tools

print("Calculator Result:")
print(calculator(10, 5, "add"))

print("\nOrder Status:")
print(get_order_status(101))
