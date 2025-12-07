from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/tracker')
def about():
    return render_template('tracker.html')

@app.route('/tips')
def tips():
    return render_template('tips.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/login')
def login():
    return render_template('login.html')


app.run(debug=True, port=4000)