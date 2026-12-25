from flask import Flask, redirect, url_for, request, jsonify, render_template, flash, json, abort

app = Flask(__name__)
app.config["SECRET_KEY"] = "FLASH_KEY"

student_db = [
    {"s_id": 1, "name": "Neel", "course" : "Python"},
    {"s_id": 2, "name": "Helen", "course" : "Java"},
    {"s_id": 3, "name": "May", "course" : "HTML"},
    {"s_id": 4, "name": "Joe", "course" : "Javascript"},
    {"s_id": 5, "name": "Sam", "course" : "Rust"}
]

# homepage
''' Display students '''
@app.get("/")
def home():    
    return render_template("index.html", student_db=student_db)

# per student page
@app.get("/student/<int:s_id>")
def student(s_id):
    print(type(s_id))
    for student in student_db:
        if student.get("s_id") == s_id:
            return render_template("student.html", student_detail=student)    
    abort(404)

# Add new student page
''' This contains form '''
@app.route("/entry", methods=["GET","POST"])
def new_student():
    if request.method == "POST":
        student_data = request.form
        name = student_data.get("name")
        course = student_data.get("course")

        if name.strip() == "" and course.strip() == "":
            flash(f"Invalid Entries","error")
            return redirect(url_for("new_student"))

        student_db.append({"s_id": len(student_db) + 1, "name": name, "course": course})
        flash(f"Added {name}","success")
        return redirect(url_for("home"))
    return render_template("entry.html")


# GET /api/students
''' Retrieves all students in JSON format '''
@app.get("/api/students")
def students():
    return jsonify(student_db)

# Error handler
@app.errorhandler(404)
def handle_error(err):
    return render_template("404.html")

if __name__ == "__main__":    
    app.run(debug=True)
