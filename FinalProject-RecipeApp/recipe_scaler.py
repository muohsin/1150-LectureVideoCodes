def scale(recipe, servings):
    adjusted_ingredients = {}
    ingredients = recipe['ingredients'] # ingredients is a dictionary
    for ingredient, quantity in ingredients.items():
        adjusted_quantity = quantity * servings
        if adjusted_quantity == int(adjusted_quantity):
            adjusted_quantity = int(adjusted_quantity)
        adjusted_ingredients[ingredient] = adjusted_quantity

    return adjusted_ingredients





