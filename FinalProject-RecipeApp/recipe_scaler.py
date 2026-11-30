
# Create a function to adjust ingredient quantities for the requested servings.
def scale(recipe, servings):

    # Create an empty dictionary to store the new ingredient quantities.
    adjusted_ingredients = {}

    # Get the ingredients from the recipe.
    # They are stored as a dictionary with ingredients and quantities.
    ingredients = recipe['ingredients']

    # Go through each ingredient and its original quantity.
    for ingredient, quantity in ingredients.items():

        # Multiply the original quantity by the number of servings.
        adjusted_quantity = quantity * servings

        # If the answer is a whole number, remove the decimal point.
        if adjusted_quantity == int(adjusted_quantity):
            adjusted_quantity = int(adjusted_quantity)

        # Save the ingredient and its new quantity in the dictionary.
        adjusted_ingredients[ingredient] = adjusted_quantity

    # Return all the adjusted ingredient quantities.
    return adjusted_ingredients
