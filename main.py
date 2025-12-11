# Welcome message
print("Welcome to the Elite 101 Chatbot!")

# Collect user information
name = input("Please enter your name: ")
age = input(f"Nice to meet you, {name}! How old are you? ")

print(f"Welcome, {name}! Oh, to be {age} again! How can I help you today?")

# Clothing dictionary with codes and items
clothing_collection = {
    "101": "Blue Jeans",
    "102": "Red T-Shirt",
    "103": "Leather Jacket",
    "104": "Sneakers",
    "105": "Sunglasses",
    "106": "Black Hat",
    "107": "Iron Man Shirt",
    "108": "Green Shoes",
    "109": "Black tie",
    "110": "White Socks",
    "111": "Black Sneakers",
    "112": "Purple Wristbands"
    }

# Function to display user options
def display_options():
    print("\nPlease choose from the following options:")
    print("1. View clothing items")
    print("2. Return an item")
    print("3. Exchange an item")
    print("4. Exit the chat")

# Main chatbot process
while True:
    display_options()
    try:
        choice = int(input("Please enter the number of your choice: "))

        if choice == 1:  # Display clothing items
            print("\nOur available clothing items:")
            for code, item in clothing_collection.items():
                print(f"Code: {code} - Item: {item}")

        elif choice == 2:  # Return an item
            return_code = input("Enter a new code for the returned item: ")
            if return_code in clothing_collection:
                print("Code already exists. Please use a unique code for the item.")
            else:
                return_item = input("Enter the name of the item you wish to return: ")
                clothing_collection[return_code] = return_item
                print(f"Thank you! {return_item} has been added to our collection with code {return_code}.")

        elif choice == 3:  # Exchange an item
            return_code = input("Enter the item code you wish to exchange: ")
            if return_code in clothing_collection:
                new_item_name = input("Enter the name of the new item you want: ")
                print(f"You have exchanged {clothing_collection[return_code]} for {new_item_name}.")
                clothing_collection[return_code] = new_item_name
            else:
                print("Item code not found. Please try again.")

        elif choice == 4:  # Exit the chat
            print(f"It was nice talking to you, {name}! Have a great day!")
            break

        else:  # Invalid choice
            print("Invalid choice. Please enter a number between 1 and 4.")
    except ValueError: # Handle inputs that don't have numbers
        print("Invalid input. Please enter a valid number.")