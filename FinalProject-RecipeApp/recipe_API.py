import requests
from requests.exceptions import RequestException
from pprint import pprint

# API address
url = 'https://recipe-1150.uc.r.appspot.com/search'

# Ask the user for an ingredient.
# search_ingredient = input('Enter ingredient name: ')


def search_sandwich_recipe(search_ingredient):

    result = {'recipe': None, 'error': None}

    try:
        # Send the ingredient to the API.
        response = requests.get(url, params={'query': search_ingredient})

        if response.status_code == 404:
            result['error'] = 'No recipe found!'

        elif response.status_code == 400:
            result['error'] = 'Bad request! Invalid or missing ingredient.'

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

            result['recipe'] = recipe # error will still be NONE

    except RequestException as e:
        print(e)
        result['error'] = 'Error making request to API'

    return result
