from models.student import Student


def create_student(db, student):

    new_student = Student(
        name=student.name,
        age=student.age,
        email=student.email
    )

    db.add(new_student)
    db.commit()

    return {"message": "Student created"}


def get_students(db):

    students = db.query(Student).all()

    return students

def update_student(db, id, student_data):

    student = db.query(Student).filter(Student.id == id).first()

    if student:

        student.name = student_data.name
        student.age = student_data.age
        student.email = student_data.email

        db.commit()

        return {"message": "Student updated"}

    return {"message": "Student not found"}



def delete_student(db, id):

    student = db.query(Student).filter(Student.id == id).first()

    if student:

        db.delete(student)
        db.commit()

        return {"message": "Student deleted"}

    return {"message": "Student not found"}





