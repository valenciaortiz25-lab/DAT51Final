from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# DATABASE CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="student_records"
)

cursor = db.cursor(dictionary=True)

# HOME PAGE
@app.route('/')
def index():
    return render_template('index.html')


# VIEW STUDENTS
@app.route('/students1')
def students():
    cursor.execute("SELECT * FROM students1")
    records = cursor.fetchall()
    return render_template('view_students.html', students=records)


# ADD STUDENT
@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['student_name']
        subject = request.form['subject']
        grade = request.form['grade']

        sql = """
        INSERT INTO students1 (student_name, subject, grade)
        VALUES (%s, %s, %s)
        """

        values = (name, subject, grade)

        cursor.execute(sql, values)
        db.commit()

        return redirect('/students1')

    return render_template('add_student.html')


# UPDATE STUDENT
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_student(id):

    if request.method == 'POST':

        name = request.form['student_name']
        subject = request.form['subject']
        grade = request.form['grade']

        sql = """
        UPDATE students1
        SET student_name=%s,
            subject=%s,
            grade=%s
        WHERE id=%s
        """

        values = (name, subject, grade, id)

        cursor.execute(sql, values)
        db.commit()

        return redirect('/students1')

    cursor.execute("SELECT * FROM students1 WHERE id=%s", (id,))
    student = cursor.fetchone()

    return render_template('update_student.html', student=student)


# DELETE STUDENT
@app.route('/delete/<int:id>')
def delete_student(id):

    cursor.execute("DELETE FROM students1 WHERE id=%s", (id,))
    db.commit()

    return redirect('/students1')


# SEARCH STUDENT
@app.route('/search', methods=['GET', 'POST'])
def search_student():

    results = []

    if request.method == 'POST':

        keyword = request.form['keyword']

        sql = """
        SELECT * FROM students1
        WHERE student_name LIKE %s
        """

        search_term = "%" + keyword + "%"

        cursor.execute(sql, (search_term,))
        results = cursor.fetchall()

    return render_template('search_student.html', students=results)


# RUN APP
if __name__ == '__main__':
    app.run(debug=True)