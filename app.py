from flask import Flask, render_template, redirect, request
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

#Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

#Create a database Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(500), nullable=False, unique=True)

    def __repr__(self):
        return f"User('{self.name}', '{self.email}')"
    
#Create the database
with app.app_context():
    db.create_all()

@app.route("/")
def index():
    users = User.query.all() #Will get all users from database
    return render_template('/index.html', users=users)

@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name")
    email = request.form.get("email")

    if name and email:
        new_user = User(name=name, email=email)
        db.session.add(new_user)
        db.session.commit()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=8000)