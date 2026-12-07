# Storing data as a list - have the names of the ingredients
# but how much of each?
# Lists use [ ] to define them
# ingredients = ['Bread slices', 'Cheese slices', 'Tablespoons of butter']

# Dictionaries in Python - like a list, but you can store one more
# piece of information for each item in that list

# dictionaries use { }
# A list of key-value pairs. Use : to connect key and value
# use , to separate key-value pairs
# the keys need to be unique. so, use the ingredient names as keys
# even though we might describe information about an ingredient and quantity as
# '2 slices of bred'


# Store the ingredient names and their original quantities
# A dictionary uses key-value pairs to organize information.

ingredients = {
    'Bread slices': 2,
    'Cheese slices': 2,
    'Tablespoons of butter': 1.5
}

# Display the original ingredients.
print("Original ingredients:")
print(ingredients)


# Ask the user how many servings they want to make.
# Use a loop to make sure the user enters a valid number.

while True:
    try:
        servings = int(input("\nHow many servings do you want to make? "))

        # Servings must be greater than zero.
        if servings > 0:
            break
        else:
            print("Please enter a number greater than zero.")

    except ValueError:
        print("Invalid input. Please enter a whole number.")


# Create an empty dictionary to store the adjusted ingredients.
adjusted_ingredients = {}


# Go through each ingredient and calculate the new quantity.
for ingredient, quantity in ingredients.items():

    # Multiply the original quantity by the number of servings.
    total_quantity = quantity * servings

    # Display the new amount for each ingredient.
    print(f"{ingredient}: {total_quantity}")

    # Save the new amount in the adjusted ingredients dictionary.
    adjusted_ingredients[ingredient] = total_quantity


# Display all the adjusted ingredients at the end.
print("\nFinal adjusted ingredients:")
print(adjusted_ingredients)

# Dictionary Review:
#
# 1. ingredients:
# This dictionary stores the original ingredient names
# and their quantities.
#
# 2. adjusted_ingredients:
# This dictionary stores the new ingredient quantities
# after calculating the number of servings.
#
# Both dictionaries help organize recipe information
# using keys and values.