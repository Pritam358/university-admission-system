from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Applicant(db.Model):
    __tablename__ = 'applicants'
    id = db.Column(db.Integer, primary_key=True)
    application_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    password = db.Column(db.String(100), nullable=False, default='student123')
    dob = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(10), nullable=True)
    address = db.Column(db.Text, nullable=True)
    level_of_study = db.Column(db.String(50), nullable=True)
    
    entrance_score = db.Column(db.Integer, nullable=False)
    board_marks = db.Column(db.Float, nullable=False)
    prev_institution = db.Column(db.String(150), nullable=True)
    passing_year = db.Column(db.Integer, nullable=True)
    
    rank = db.Column(db.Integer, nullable=True)
    preferred_department = db.Column(db.String(100), nullable=False)
    second_preference = db.Column(db.String(100), nullable=True)
    intake = db.Column(db.String(20), nullable=True)
    
    allocated_department = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(20), default='Pending') # Pending, Confirmed, Waiting, Rejected

    documents = db.relationship('Document', backref='applicant', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'application_id': self.application_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'dob': self.dob.isoformat() if self.dob else None,
            'gender': self.gender,
            'address': self.address,
            'level_of_study': self.level_of_study,
            'entrance_score': self.entrance_score,
            'board_marks': self.board_marks,
            'prev_institution': self.prev_institution,
            'passing_year': self.passing_year,
            'rank': self.rank,
            'preferred_department': self.preferred_department,
            'second_preference': self.second_preference,
            'intake': self.intake,
            'allocated_department': self.allocated_department,
            'status': self.status,
            'documents': [doc.to_dict() for doc in self.documents]
        }

class Department(db.Model):
    __tablename__ = 'departments'
    id = db.Column(db.Integer, primary_key=True)
    department_name = db.Column(db.String(100), unique=True, nullable=False)
    total_seats = db.Column(db.Integer, nullable=False)
    filled_seats = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            'id': self.id,
            'department_name': self.department_name,
            'total_seats': self.total_seats,
            'filled_seats': self.filled_seats
        }

class Document(db.Model):
    __tablename__ = 'documents'
    id = db.Column(db.Integer, primary_key=True)
    application_id = db.Column(db.String(20), db.ForeignKey('applicants.application_id'), nullable=False)
    document_type = db.Column(db.String(50), nullable=False) # ID, Marksheet
    filename = db.Column(db.String(255), nullable=True) # Stored filename
    status = db.Column(db.String(20), default='Pending') # Pending, Verified, Rejected

    def to_dict(self):
        return {
            'id': self.id,
            'application_id': self.application_id,
            'document_type': self.document_type,
            'filename': self.filename,
            'status': self.status
        }
