from flask import Flask, render_template, request
from faker import Faker
from markupsafe import escape
import pandas as pd
import requests


app = Flask(__name__)

"""@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"""

@app.route('/')
def index():
    return 'Index Page'

@app.route('/hello')
def hello():
    return 'Hello, World'

@app.route('/user/<username>')
def show_user_profile(username):
    # show the user profile for that user
    return f'User {escape(username)}'

@app.route('/post/<int:post_id>')
def show_post(post_id):
    # show the post with the given id, the id is an integer
    return f'Post {post_id}'

@app.route('/path/<path:subpath>')
def show_subpath(subpath):
    # show the subpath after /path/
    return f'Subpath {escape(subpath)}'

@app.route('/projects/')
def projects():
    return 'The project page'

@app.route('/about')
def about():
    return 'The about page'

@app.route('/requirements')
def requirements():
    with open('requirements.txt') as reqs:
        reqs_list = reqs.read().split()
        return render_template('requirements.html', reqs=reqs_list)
            
@app.route('/generate_users')
def gen_users():
    count = int(request.args.get('count'))
    fake = Faker()
    users_list = [f'{fake.name().split()[0]} {fake.email()}' for _ in range(count)]
    return render_template('generate_users.html', users=users_list)

@app.route('/mean')
def mean():
    df = pd.read_csv('hw.csv')
    mean_height_cm = df.loc[:, 'Height(Inches)'].mean() * 2.54
    mean_weight_kg = df.loc[:, 'Weight(Pounds)'].mean() * 0.4536
    return render_template('mean.html', mean_height_cm=mean_height_cm, mean_weight_kg=mean_weight_kg)

@app.route('/space')
def space():
    r = requests.get('http://api.open-notify.org/astros.json')
    number = r.json()['number']
    return f'Current astronauts number: {number}'
    