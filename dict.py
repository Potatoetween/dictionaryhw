# A dictionary of key-value pairs
fruits = {
    "apple": "red",
    "banana": "yellow",
    "grape": "purple",
    "orange": "orange"
}

# Ask the user for a key
key = input("Enter a key: ").strip().lower()

# Look up the key
if key in fruits:
    print(f"The value for '{key}' is: {fruits[key]}")
else:
    print(f"Sorry, '{key}' was not found.")