from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------------- DUMMY STUDENT DATA ----------------
students = [
    {"name": "Rahul", "email": "rahul@gmail.com", "branch": "MCA", "cgpa": 8.2, "backlogs": 0},
    {"name": "Ananya", "email": "ananya@gmail.com", "branch": "MCA", "cgpa": 7.5, "backlogs": 0},
    {"name": "Ravi", "email": "ravi@gmail.com", "branch": "CS", "cgpa": 6.8, "backlogs": 1},
    {"name": "Sneha", "email": "sneha@gmail.com", "branch": "CS", "cgpa": 9.0, "backlogs": 0},
]

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        return redirect(url_for(role + "_dashboard"))
    return render_template('login.html')


# ---------------- STUDENT ----------------
@app.route('/student_dashboard')
def student_dashboard():
    return render_template('student_dashboard.html')


# ---------------- TPO ----------------
@app.route('/tpo_dashboard')
def tpo_dashboard():
    return render_template('tpo_dashboard.html')


# ---------------- ALUMNI ----------------
@app.route('/alumni_dashboard')
def alumni_dashboard():
    return render_template('alumni_dashboard.html')


# ---------------- CREATE DRIVE + CRITERIA ENGINE ----------------
@app.route('/create_drive', methods=['POST'])
def create_drive():
    company = request.form['company']
    min_cgpa = float(request.form['min_cgpa'])
    max_backlogs = int(request.form['max_backlogs'])
    branch = request.form['branch']

    # Criteria Engine Logic
    eligible = [
        student for student in students
        if student["cgpa"] >= min_cgpa
        and student["backlogs"] <= max_backlogs
        and student["branch"] == branch
    ]

    return render_template("eligible_students.html",
                           company=company,
                           eligible_students=eligible)


if __name__ == '__main__':
    app.run(debug=True)