# Basic function syntax
def function_name():
    print("Hello World")
    
function_name()

def greet_person(name):
    print(f"Hello {name}")


# Calling a function
greet_person("Alice")

greet_person("Bob")

# num1 = 10  variable created outside of a function would be global scope

# Required parameters
def add_numbers(a, b):
    result = a + b  # variable created in a function is local scope
    print(f"{a} + {b} = {result}")
    
    
add_numbers(5, 10)
add_numbers(5, 120)
# add_numbers(30)


# Optional Parameters
def greet_with_title(name, title="Mr./Ms."):
    print(f"Hello, {title} {name}")
    
greet_with_title("Alice")
greet_with_title("Alice", "Mrs.")

# Multiple Parameters
def create_profile(name, age, city="Unknown"):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")
    
create_profile("Alice", 25)
create_profile("Bob", 30, "New York")

# Function without a return (returns None)
def print_sum(a, b):
    result = a + b
    print(f"Sum is {result}")

# Function with a return
def calculate_sum(a, b):
    result = a + b
    return result


print_sum(4, 9)
# Using return values
total = calculate_sum(5, 8)
print(f"The total is {total}")


# Return with message
def divide_safely(a, b):
    if b == 0:
        return "Cannot divide by 0"
    else:
        return a / b
    
result1 = divide_safely(10, 2)
result2 = divide_safely(10, 0)

print(result1)
print(result2)


def compound_interest(principal, rate=0.05, years=1):
    result = principal * (1 + rate) ** years
    return result

def compound_interest_print(principal, rate=0.05, years=1):
    result = principal * (1 + rate) ** years
    print(result)


def divide_with_remainder(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder


interest = compound_interest(3000)
interest2 = compound_interest_print(3000)
print(interest + 500)
print(interest2 + 500)

division = divide_with_remainder(10, 3)
print(division)