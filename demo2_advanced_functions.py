# Multiple return values

def get_name_parts(full_name):
    parts = full_name.split()  # "Alice Johnson" using split ["Alice", "Johnson"]
    if len(parts) >= 2:
        first_name = parts[0]  # This gets the first item in the list
        last_name = parts[-1]  # This gets the last item in the list
        return first_name, last_name
    else:
        return full_name, "Please provide a first name and last name seperated by a space"
    

# Unpacking return values
first, last = get_name_parts("Alice Johnson")
print(f"First: {first}, Last: {last}")

# Keyword Arguments
def create_user(name, age, city, country="USA"):
    return f"{name} ({age}) from {city}, {country}"

# Different ways to call with keyword arguments
user1 = create_user("Alice", 25, "Seatlle")
user2 = create_user(age=30, name="Bob", city="Boston")
user3 = create_user("Charlie", city="Toronto", age=35, country="Canada")


# Global variable
total_users = 0

def add_user(name):
    # Local variable
    welcome_message = f"Welcome, {name}"
    print(welcome_message)
    return welcome_message

def increment_user_count():
    global total_users
    total_users += 1
    print(f"Total Users: {total_users}")
    

add_user("Alice")
increment_user_count()
add_user("Bob")
increment_user_count()
# print(welcome_message) This will cause an error because this is a local variable to the function add_user()

def manage_users():
    user_count = 0 # Local to this function
    
    def add_user_local():
        nonlocal user_count
        user_count += 1
        return user_count

    return add_user_local

counter = manage_users()
print(counter())
print(counter())


def process_user_data_badly(user_list, name, email, age):
    # Validate data
    if not name or not email:
        print("Error: Missing required fields")
        return False, "Missing required fields"
    
    # Process data
    name = name.title()
    email = email.lower()
    
    # Add to user list
    user_info = f"{name}, {email}, {age}"
    user_list.appen(user_info)

    # Send a notification
    print(f"Welcome email sent to {email}")
    
    return True


def validate_user_data(name, email, age):
    """Validate user input data"""
    if not name:
        return False, "Name is required"
    if not email or "@" not in email:
        return False, "Valid email is required"
    if age < 0 or age > 120:
        return False, "Age must be between 0 and 120"
    return True, "Valid"

def format_user_data(name, email):
    """Format user data consistently"""
    return name.title(), email.lower()

def save_user(user_list, name, email, age):
    """Save user to list storage"""
    try:
        user_info = f"{name}, {email}, {age}"
        user_list.append(user_info)
        return True, "User saved Successfully"
    except Exception as e:
        return False, f"Error saving user: {e}"
    
def process_user_well(user_list, name, email, age):
    """Process new user with proper error handling"""
    # Step 1: Validate
    is_valid, message = validate_user_data(name, email, age)
    if not is_valid:
        return False, message
    
    # Step 2: Format
    formatted_name, formatted_email = format_user_data(name, email)

    # Step 3: Save to list
    success, save_message = save_user(user_list, formatted_name, formatted_email, age)
    if not success:
        return False, save_message
    
        
    print(user_list)
    
    return True, "User processed successfully"


is_processed, message = process_user_well([], "Alice", "Alice@mail.com", 25)

print(message)