from flask import Flask
app=Flask(__name__)

@app.route("/")

def home():
    return 'Welcome to the Employee api'
app.run(debug=True)