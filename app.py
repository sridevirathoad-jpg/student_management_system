from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

from config import Config
from models import db, Student

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


# Create database tables
with app.app_context():
    db.create_all()


# Home dashboard
@app.route("/")
def dashboard():

    total_students = Student.query.count()

    return render_template(
        "dashboard.html",
        total_students=total_students
    )


# Display students
@app.route("/students")
def students():

    search = request.args.get("search", "").strip()

    query = Student.query

    if search:
        query = query.filter(
            db.or_(
                Student.name.ilike(f"%{search}%"),
                Student.usn.ilike(f"%{search}%")
            )
        )

    all_students = query.order_by(Student.id.desc()).all()

    return render_template(
        "students.html",
        students=all_students
    )


# Add student
@app.route("/add_student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        student = Student(
            name=request.form.get("name", "").strip(),
            usn=request.form.get("usn", "").strip(),
            email=request.form.get("email", "").strip(),
            phone=request.form.get("phone", "").strip(),
            gender=request.form.get("gender", ""),
            department=request.form.get("department", ""),
            semester=request.form.get("semester") or None,
            admission_year=request.form.get("admission_year") or None,
            address=request.form.get("address", "").strip()
        )

        if not student.name or not student.usn or not student.email:
            flash("Name, USN and email are required.", "danger")
            return render_template("add_student.html")

        if Student.query.filter_by(usn=student.usn).first():
            flash("USN already exists.", "danger")
            return render_template("add_student.html")

        if Student.query.filter_by(email=student.email).first():
            flash("Email already exists.", "danger")
            return render_template("add_student.html")

        try:
            db.session.add(student)
            db.session.commit()

            flash("Student added successfully!", "success")

            return redirect(url_for("students"))

        except Exception:
            db.session.rollback()
            flash("Could not save student. Check the details.", "danger")

    return render_template("add_student.html")


# Edit student
@app.route("/edit_student/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    student = db.get_or_404(Student, id)

    if request.method == "POST":

        student.name = request.form.get("name", "").strip()
        student.usn = request.form.get("usn", "").strip()
        student.email = request.form.get("email", "").strip()
        student.phone = request.form.get("phone", "").strip()
        student.gender = request.form.get("gender", "")
        student.department = request.form.get("department", "")
        student.semester = request.form.get("semester") or None
        student.admission_year = request.form.get("admission_year") or None
        student.address = request.form.get("address", "").strip()

        if not student.name or not student.usn or not student.email:
            flash("Name, USN and email are required.", "danger")
            return render_template("edit_student.html", student=student)

        try:
            db.session.commit()
            flash("Student updated successfully!", "success")
            return redirect(url_for("students"))

        except Exception:
            db.session.rollback()
            flash("Update failed. Check for duplicate USN or email.", "danger")

    return render_template("edit_student.html", student=student)


# Delete student
@app.route("/delete_student/<int:id>", methods=["POST"])
def delete_student(id):

    student = db.get_or_404(Student, id)

    db.session.delete(student)
    db.session.commit()

    flash("Student deleted successfully!", "success")

    return redirect(url_for("students"))


if __name__ == "__main__":
    app.run(debug=True)