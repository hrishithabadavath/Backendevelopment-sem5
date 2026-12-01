
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import date

# Database connection
engine = create_engine("sqlite:///students.db", echo=True)

# Create base class
Base = declarative_base()

# Create database session
Session = sessionmaker(bind=engine)
session = Session()


# Department Model
class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)

    students = relationship("Student", back_populates="department")
    courses = relationship("Course", back_populates="department")


# Student Model
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    branch = Column(String(50), nullable=False)
    enrollment_date = Column(Date)
    department_id = Column(Integer, ForeignKey("departments.id"))

    department = relationship("Department", back_populates="students")
    enrollments = relationship(
        "Enrollment",
        back_populates="student",
        cascade="all, delete-orphan"
    )


# Course Model
class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    credits = Column(Integer, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))

    department = relationship("Department", back_populates="courses")
    enrollments = relationship(
        "Enrollment",
        back_populates="course",
        cascade="all, delete-orphan"
    )


# Enrollment Model
class Enrollment(Base):
    __tablename__ = "enrollments"

    student_id = Column(Integer, ForeignKey("students.id"), primary_key=True)
    course_id = Column(Integer, ForeignKey("courses.id"), primary_key=True)
    semester = Column(String(20), nullable=False)
    grade = Column(String(2))

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")


# Create database tables
Base.metadata.create_all(engine)


# CREATE: Add Department and Student
department = session.query(Department).filter_by(name="Computer Science").first()

if department is None:
    department = Department(name="Computer Science")
    session.add(department)
    session.commit()

new_student = session.query(Student).filter_by(
    email="aarav@upes.ac.in"
).first()

if new_student is None:
    new_student = Student(
        name="Aarav",
        email="aarav@upes.ac.in",
        branch="CSE",
        enrollment_date=date(2024, 8, 1),
        department=department
    )

    session.add(new_student)
    session.commit()
    print("Student created successfully!")


# READ: Retrieve students by branch
print("\nStudents in CSE branch:")

students = session.query(Student).filter(
    Student.branch == "CSE"
).all()

for student in students:
    print(student.id, student.name, student.email, student.branch)


# UPDATE: Update student branch
student_to_update = session.query(Student).filter_by(
    email="aarav@upes.ac.in"
).first()

if student_to_update:
    student_to_update.branch = "ECE"
    session.commit()
    print("\nStudent branch updated successfully!")

# DELETE: Delete student
student_to_delete = session.query(Student).filter_by(
    email="aarav@upes.ac.in"
).first()

if student_to_delete:
    session.delete(student_to_delete)
    session.commit()
    print("Student deleted successfully!")


# Close database session
session.close()
print("\nDatabase operations completed successfully!")
