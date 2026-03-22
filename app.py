from flask import Flask, render_template

app = Flask(__name__)
global count
count = 0

products = [
    {
        'name': 'marshmallow',
        'price': 8,
        'available': 3
    },
    {
        'name': 'chocolate',
        'price': 10,
        'available': 11
    },
    {
        'name': 'Pineapple Lumps',
        'price': 2,
        'available': 0
    },
    {
        'name': 'Pineapple Lumps',
        'price': 2,
        'available': 0
    },
    {
        'name': 'Pineapple Lumps',
        'price': 2,
        'available': 0
    },
    {
        'name': 'Pineapple Lumps',
        'price': 2,
        'available': 0
    },
    {
        'name': 'Pineapple Lumps',
        'price': 2,
        'available': 0
    },
    {
        'name': 'Pineapple Lumps',
        'price': 2,
        'available': 0
    },
    
]

@app.route("/")
def hello_world():
    global count
    count += 1
    return render_template('index.html', count=count, products=products)

if __name__ == "__main__":
    app.run(debug=True)