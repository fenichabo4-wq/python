from flask import Flask, render_template, request, url_for,redirect
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, IntegerField
from wtforms.validators import Length, InputRequired

#intiate project
var = Flask(__name__)

#database config
var.config['SQLALCHEMY_DATABASE_URI']='sqlite:///doom.db'
var.config['SECRET_KEY']='wololo'

#instance of db
db = SQLAlchemy(var)

#table
class Student(db.Model):
    idz = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(40), nullable = False)
    email = db.Column(db.String(40), nullable = False, unique = True)
    course = db.Column(db.String(40), nullable = False)

#form for students
class StudentForm(FlaskForm):
    name = StringField('STUDENT_NAME', validators=[InputRequired(), Length(min=5, max=20)],render_kw={'placeholder':'Enter Name'})
    email = StringField('EMAIL', validators=[InputRequired()],render_kw={'placeholder':'Enter Email'})
    course = StringField('COURSE', validators=[InputRequired(), Length(min=4, max=20)],render_kw={'placeholder':'Enter Course'})

#views
@var.route('/')
def index():
    return render_template('index.html')

@var.route('/register',methods = ['GET', 'POST'])
def register():
    form = StudentForm()
    if form.validate_on_submit():
        record = Student(name = form.name.data, email = form.email.data, course = form.course.data)
        db.session.add(record)
        db.session.commit()
        return redirect(url_for('view'))
    return render_template('register.html', form = form)

@var.route('/edit')
def edit():
    return render_template('edit.html')

@var.route('/view')
def view():
    studentlog = Student.query.all()
    return render_template('view.html')

with var.app_context():
    db.create_all()

if __name__ == '__main__':
    var.run(debug=True)