from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_cors import CORS
from datetime import datetime, date
from database import db, init_db, seed_departments
from models import Applicant, Department, Document
from merit_logic import generate_merit_list
from seat_allocation import allocate_seats
from email_mock import notify_application_received, notify_document_status_update
from sqlalchemy import func
import os
from werkzeug.utils import secure_filename
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///university.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize Database
db.init_app(app)
init_db(app)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/apply', methods=['POST'])
def apply():
    # Handle Multipart Form Data
    data = request.form
    files = request.files
    required_fields = ['firstName', 'lastName', 'email', 'phone', 'dob', 'entranceScore', 'boardMarks', 'programPreference']
    
    # Validation
    for field in required_fields:
        val = data.get(field)
        if val is None or val == '':
            return jsonify({'error': f'Missing required field: {field}'}), 400
            
    try:
        # Check if email already exists
        if Applicant.query.filter_by(email=data.get('email')).first():
            return jsonify({'error': 'Email already registered'}), 400
            
        # Create Sequential Application ID
        count = Applicant.query.count()
        app_id = f"GVU-2026-{count + 1:04d}"
        
        # Parse DOB
        dob = datetime.strptime(data.get('dob'), '%Y-%m-%d').date()
        
        new_applicant = Applicant(
            application_id=app_id,
            name=f"{data.get('firstName')} {data.get('lastName')}",
            email=data.get('email'),
            phone=data.get('phone'),
            dob=dob,
            gender=data.get('gender'),
            address=data.get('address'),
            level_of_study=data.get('levelOfStudy'),
            entrance_score=int(data.get('entranceScore', 0)),
            board_marks=float(data.get('boardMarks', 0)),
            prev_institution=data.get('prevInstitution'),
            passing_year=int(data.get('passingYear', 0)) if data.get('passingYear') else None,
            preferred_department=data.get('programPreference'),
            second_preference=data.get('secondPreference'),
            intake=data.get('intake'),
            password='password@123', # Default password as per requirement
            status='Pending'
        )
        
        db.session.add(new_applicant)
        
        docs = []

        if 'idProof' in files and files['idProof'].filename:
            f = files['idProof']
            fname = secure_filename(f"{app_id}_ID_{f.filename}")
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], fname))
            docs.append(Document(application_id=app_id, document_type='ID Proof', filename=fname, status='Pending'))
        else:
             docs.append(Document(application_id=app_id, document_type='ID Proof', filename=None, status='Pending'))

        if 'transcript' in files and files['transcript'].filename:
            f = files['transcript']
            fname = secure_filename(f"{app_id}_Marksheet_{f.filename}")
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], fname))
            docs.append(Document(application_id=app_id, document_type='Marksheet', filename=fname, status='Pending'))
        else:
             docs.append(Document(application_id=app_id, document_type='Marksheet', filename=None, status='Pending'))

        db.session.add_all(docs)
        
        db.session.commit()
        
        # Trigger Mock Email
        notify_application_received(new_applicant.email, new_applicant.name, app_id)
        
        return jsonify({'message': 'Application submitted successfully', 'application_id': app_id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/merit-list', methods=['GET'])
def get_merit_list():
    # Sort by rank
    applicants = Applicant.query.order_by(Applicant.rank).all()
    return jsonify([a.to_dict() for a in applicants])

@app.route('/seat-status', methods=['GET'])
def get_seat_status():
    departments = Department.query.all()
    return jsonify([d.to_dict() for d in departments])

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    role = data.get('role')
    email = data.get('email')
    password = data.get('password')

    if role == 'admin':
        if email == 'admin@gvu.edu' and password == 'admin123':
            return jsonify({'message': 'Login successful', 'role': 'admin', 'name': 'Administrator'}), 200
        return jsonify({'error': 'Invalid admin credentials'}), 401

    elif role == 'student':
        student = Applicant.query.filter_by(email=email).first()
        if student and student.password == password:
            return jsonify({
                'message': 'Login successful',
                'role': 'student',
                'name': student.name,
                'application_id': student.application_id,
                'student_data': student.to_dict()
            }), 200
        return jsonify({'error': 'Invalid student credentials'}), 401

    return jsonify({'error': 'Invalid role selected'}), 400

@app.route('/change-password', methods=['POST'])
def change_password():
    data = request.json
    email = data.get('email')
    old_password = data.get('oldPassword')
    new_password = data.get('newPassword')
    
    student = Applicant.query.filter_by(email=email).first()
    if student and student.password == old_password:
        student.password = new_password
        db.session.commit()
        return jsonify({'message': 'Password updated successfully'}), 200
    
    return jsonify({'error': 'Invalid current password'}), 401

@app.route('/update-document-status', methods=['POST'])
def update_document_status():
    data = request.json
    app_id = data.get('application_id')
    doc_type = data.get('document_type')
    new_status = data.get('status')
    
    doc = Document.query.filter_by(application_id=app_id, document_type=doc_type).first()
    if doc:
        doc.status = new_status
        db.session.commit()
        
        # Notify user
        applicant = Applicant.query.filter_by(application_id=app_id).first()
        if applicant:
            notify_document_status_update(applicant.email, applicant.name, doc_type, new_status)
            
        return jsonify({'message': 'Document status updated successfully'}), 200
    return jsonify({'error': 'Document not found'}), 404

@app.route('/admin/run-allocation', methods=['POST'])
def run_allocation():
    try:
        generate_merit_list()
        allocate_seats()
        return jsonify({'message': 'Merit list generated and seats allocated successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/applicants', methods=['GET'])
def get_applicants():
    applicants = Applicant.query.order_by(Applicant.id.desc()).all()
    return jsonify([a.to_dict() for a in applicants])

@app.route('/admin/stats', methods=['GET'])
def get_stats():
    total_applicants = Applicant.query.count()
    verified_docs = Document.query.filter_by(status='Verified').count()
    # Sum of filled seats across all departments
    seats_allocated = db.session.query(func.sum(Department.filled_seats)).scalar() or 0
    pending_action = Applicant.query.filter_by(status='Pending').count()
    
    return jsonify({
        'total': total_applicants,
        'verified': verified_docs,
        'allocated': seats_allocated,
        'pending': pending_action
    })

@app.route('/download-offer-letter/<application_id>')
def download_offer_letter(application_id):
    student = Applicant.query.filter_by(application_id=application_id).first()
    
    if not student:
        return jsonify({'error': 'Student not found'}), 404

    # Demo Mode: If no seat allocated, pick a random one for the PDF so the user can see it works
    allocated_dept = student.allocated_department
    if not allocated_dept:
        import random
        # Fetch actual departments to pick from
        depts = [d.department_name for d in Department.query.all()]
        if depts:
            allocated_dept = random.choice(depts)
        else:
            allocated_dept = "Computer Science (Demo)"

    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width / 2, height - 100, "Pritam University")
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2, height - 130, "OFFER OF ADMISSION")
    
    c.line(50, height - 140, width - 50, height - 140)
    
    # Details
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 200, f"Date: {date.today().strftime('%B %d, %Y')}")
    c.drawString(50, height - 230, f"To,")
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 245, f"{student.name}")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 260, f"Application ID: {student.application_id}")
    
    # Body
    text_y = height - 320
    c.drawString(50, text_y, "Dear Applicant,")
    
    text_y -= 30
    c.drawString(50, text_y, "We are pleased to inform you that you have been provisionally selected for admission")
    text_y -= 20
    c.drawString(50, text_y, "to the following program at Pritam University:")
    
    text_y -= 40
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width / 2, text_y, allocated_dept)
    
    text_y -= 50
    c.setFont("Helvetica", 12)
    c.drawString(50, text_y, "Please report to the University Admissions Office with your original documents")
    text_y -= 20
    c.drawString(50, text_y, "for verification within 7 days.")
    
    # Footer
    c.drawString(50, text_y - 100, "Sincerely,")
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, text_y - 130, "Director of Admissions")
    c.setFont("Helvetica", 12)
    c.drawString(50, text_y - 145, "Pritam University")
    
    c.save()
    buffer.seek(0)
    
    return send_file(buffer, as_attachment=True, download_name=f"GVU_Offer_Letter_{student.application_id}.pdf", mimetype='application/pdf')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
