
# Import Flask tools to create the website, receive user input,
# and display HTML pages.
from flask import Flask, request, render_template

# Import the function that searches for sandwich recipes.
from recipe_API import search_sandwich_recipe

# Import the function that adjusts ingredient quantities.
from recipe_scaler import scale


# Create our Flask application.
app = Flask(__name__)


# This route opens the homepage when someone visits the website.
@app.route('/')
def homepage():

    # Display the home page where users can search for recipes.
    return render_template('home.html')


# This route handles the recipe search when the user submits the form.
@app.route('/search')
def search():

    # Get the information entered by the user from the search form.
    form_data = request.args.to_dict()

    # Get the ingredient name and remove any extra spaces.
    ingredient = form_data['ingredient'].strip()

    try:
        # Get the number of servings and convert it into an integer.
        servings = int(form_data['servings'])

        # Make sure the user enters a number between 1 and 50.
        if servings < 1 or servings > 50:
            return render_template(
                'error.html',
                error='Enter a number of servings between 1 and 50'
            )

    except ValueError:
        # Show an error if the servings value is not a valid number.
        return render_template(
            'error.html',
            error='Enter a number of servings'
        )

    # Search the recipe API using the ingredient entered by the user.
    results = search_sandwich_recipe(ingredient)

    # Get the recipe information and any error message from the results.
    recipe = results['recipe']
    error = results['error']

    # Print the recipe information to help us check the results.
    print(recipe)

    # show all the available recipe fields
    # print(recipe.keys())


    # Check if a recipe was found.
    if recipe:

        # Adjust the ingredient quantities based on the requested servings.
        scaled_ingredients = scale(recipe, servings)

        # Replace the original quantities with the adjusted quantities.
        recipe['ingredients'] = scaled_ingredients

        # Display the results page with the ingredient, servings, and recipe.
        return render_template(
            'results.html',
            ingredient=ingredient,
            servings=servings,
            recipe=recipe
        )

    else:
        # If no recipe was found, display an error message.
        return render_template('error.html', error=error)


# This checks whether we are running this Python file directly.
if __name__ == '__main__':

    # Start the Flask application.
    app.run()
