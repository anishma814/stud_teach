from models.teacher import Teacher

def create_teacher(db, teacher):

    new_teacher = Teacher(
        name=teacher.name,
        subject=teacher.subject,
        email=teacher.email
    )

    db.add(new_teacher)
    db.commit()

    return {"message": "Teacher created"}


def get_teachers(db):

    teachers = db.query(Teacher).all()

    return teachers


def update_teacher(db, id, teacher_data):

    teacher = db.query(Teacher).filter(Teacher.id == id).first()

    if teacher:

        teacher.name = teacher_data.name
        teacher.subject = teacher_data.subject
        teacher.email = teacher_data.email

        db.commit()

        return {"message": "Teacher updated"}

    return {"message": "Teacher not found"}


def delete_teacher(db, id):

    teacher = db.query(Teacher).filter(Teacher.id == id).first()

    if teacher:

        db.delete(teacher)
        db.commit()

        return {"message": "Teacher deleted"}

    return {"message": "Teacher not found"}