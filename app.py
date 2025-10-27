from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Flask setup 
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///seasons.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key'

db = SQLAlchemy(app)

#  Model 
class UserSeason(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    favorite_season = db.Column(db.String(20), nullable=False)
    comment = db.Column(db.String(250), nullable=True)

# gets current season and emoji 
def current_season():
    month = datetime.now().month
    if month in [12,1,2]:
        return "Winter", "❄️"
    elif month in [3,4,5]:
        return "Spring", "🌸"
    elif month in [6,7,8]:
        return "Summer", "☀️"
    else:
        return "Autumn", "🍂"

#  Create tables if they don't exist
with app.app_context():
    db.create_all()

#  Routes 
@app.route('/', methods=['GET', 'POST'])
def index():
    season, emoji = current_season()
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        favorite_season = request.form['favorite_season']
        comment = request.form['comment']
        new_user = UserSeason(name=name, email=email, favorite_season=favorite_season, comment=comment)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('index'))

    users = UserSeason.query.all()
    return render_template('index.html', users=users, season=season, emoji=emoji)

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    user = UserSeason.query.get_or_404(id)
    if request.method == 'POST':
        user.name = request.form['name']
        user.email = request.form['email']
        user.favorite_season = request.form['favorite_season']
        user.comment = request.form['comment']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('update.html', user=user)

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    user = UserSeason.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('index'))

# Run 
if __name__ == '__main__':
    app.run(debug=True)
