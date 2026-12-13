from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Student(db.Model):

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    usn = db.Column(db.String(20), unique=True, nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    phone = db.Column(db.String(15))

    gender = db.Column(db.String(20))

    department = db.Column(db.String(50))

    semester = db.Column(db.Integer)

    admission_year = db.Column(db.Integer)

    address = db.Column(db.Text)