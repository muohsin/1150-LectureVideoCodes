from flask import Flask, request, render_template
from recipe_API import search_sandwich_recipe
from recipe_scaler import scale



app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template('home.html')


@app.route('/search')
def search():
    # ingredient=peanut+butter%servings=9
    # { 'ingredients': 'peanut butter', 'servings': '9' }
    form_data = request.args.to_dict()
    ingredient = form_data['ingredient'].strip()

    try:
        servings = int(form_data['servings'])
        if servings < 1 or servings > 50:
            return render_template('error.html', error='Enter a number of servings between 1 and 50')
    except ValueError:
        return render_template('error.html', error='Enter a number of servings')

    # make API call, get recipe info
    results = search_sandwich_recipe(ingredient)

    recipe = results['recipe']
    error = results['error']

    print(recipe)

    if recipe:
        scaled_ingredients = scale(recipe, servings)
        recipe['ingredients'] = scaled_ingredients
        return render_template('results.html', ingredient=ingredient, servings=servings, recipe=recipe)
    else:
        return render_template('error.html', error=error)


if __name__ == '__main__':
    app.run()