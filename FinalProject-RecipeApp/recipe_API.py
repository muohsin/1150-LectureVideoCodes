import requests
from requests.exceptions import RequestException
from pprint import pprint

# API address
url = 'https://recipe-1150.uc.r.appspot.com/search'

# Ask the user for an ingredient.
# search_ingredient = input('Enter ingredient name: ')


def search_sandwich_recipe(search_ingredient):

    try:
        # Send the ingredient to the API.
        response = requests.get(url, params={'query': search_ingredient})

        if response.status_code == 404:
            return'No recipe found!'

        elif response.status_code == 400:
            return'Bad request! Invalid or missing ingredient.'

        else:
            # Convert the API response into Python data.
            recipe = response.json()
            #
            # # Get information from the recipe.
            # name = recipe['name']
            # ingredients = recipe['ingredients']
            # instructions = recipe['instructions']
            #
            # # Display the recipe name.
            # print(name)
            #
            # # Display ingredients.
            # print('\nIngredients\n')
            #
            # for ingredient, quantity in ingredients.items():
            #     print(f'* {ingredient}, {quantity}')
            #
            # # Display instructions.
            # print('\nInstructions\n')
            #
            # for step in instructions:
            #     print(step)

            return recipe

    except RequestException as e:
        print(e)
        return'Error making request to API'
