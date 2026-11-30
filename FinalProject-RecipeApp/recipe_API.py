
# Import requests so Python can communicate with the recipe API.
import requests

# Import RequestException to handle problems when making API requests.
from requests.exceptions import RequestException

# Import pprint to display information in a more organized way.
from pprint import pprint


# This is the web address where our application searches for recipes.
url = 'https://recipe-1150.uc.r.appspot.com/search'


# Create a function that searches for a sandwich recipe
# based on the ingredient entered by the user.
def search_sandwich_recipe(search_ingredient):

    # Create a dictionary to store the recipe or an error message.
    result = {'recipe': None, 'error': None}

    try:
        # Send the ingredient to the API and wait for the response.
        response = requests.get(url, params={'query': search_ingredient})

        # Check if the API could not find a matching recipe.
        if response.status_code == 404:
            result['error'] = 'No recipe found!'

        # Check if the request was missing information or was invalid.
        elif response.status_code == 400:
            result['error'] = 'Bad request! Invalid or missing ingredient.'

        else:
            # Convert the API response into Python data.
            recipe = response.json()

            # Save the recipe in our result dictionary.
            # The error stays None because no error was found.
            result['recipe'] = recipe

    except RequestException as e:
        # Display the error if something goes wrong with the API request.
        print(e)

        # Save an error message so the main application can display it.
        result['error'] = 'Error making request to API'

    # Send the recipe information or error message back to app.py.
    return result

