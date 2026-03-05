from flask import Flask, render_template
import random # Πρόσθεσε αυτό στην κορυφή του αρχείου


app = Flask(__name__)

@app.route('/')
def home():
    # Για τώρα παράγουμε έναν τυχαίο αριθμό για να φαίνεται ζωντανό
    online_users = random.randint(1, 5) 
    return render_template('index.html', online_count=online_users)



if __name__ == '__main__':
    app.run(debug=True)