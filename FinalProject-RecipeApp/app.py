from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template('home.html')


@app.route('/search')
def search():
    # ingredient=peanut+butter%servings=9
    # { 'ingredients': 'peanut butter', 'servings': '9' }
    form_data = request.args.to_dict()
    ingredient = form_data['ingredient']
    servings = int(form_data['servings'])


    return render_template('results.html', ingredient=ingredient, servings=servings)



if __name__ == '__main__':
    app.run(debug=True)