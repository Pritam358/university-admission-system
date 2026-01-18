from models import db, Department

def init_db(app):
    with app.app_context():
        db.create_all()
        seed_departments()

def seed_departments():
    departments = [
        {'name': 'Computer Science (CSE)', 'seats': 120},
        {'name': 'AI & Data Science', 'seats': 60},
        {'name': 'Information Tech (IT)', 'seats': 60},
        {'name': 'Cyber Security', 'seats': 60},
        {'name': 'Electronics (ECE)', 'seats': 120},
        {'name': 'Mechanical Eng.', 'seats': 120},
        {'name': 'Civil Engineering', 'seats': 120},
        {'name': 'Electrical (EEE)', 'seats': 60},
        {'name': 'Aerospace Eng.', 'seats': 30},
        {'name': 'Robotics & Auto.', 'seats': 30},
        {'name': 'Biotechnology', 'seats': 60},
        {'name': 'Chemical Eng.', 'seats': 60},
        {'name': 'Automobile Eng.', 'seats': 60},
        {'name': 'Marine Eng.', 'seats': 30},
        {'name': 'Architecture (B.Arch)', 'seats': 40},
        {'name': 'Environmental Eng.', 'seats': 30},
        {'name': 'Mechatronics', 'seats': 60},
        {'name': 'Food Technology', 'seats': 40},
        {'name': 'Biomedical Eng.', 'seats': 30},
        {'name': 'Software Eng.', 'seats': 60}
    ]
    
    added_count = 0
    for dept in departments:
        existing = Department.query.filter_by(department_name=dept['name']).first()
        if not existing:
            new_dept = Department(department_name=dept['name'], total_seats=dept['seats'])
            db.session.add(new_dept)
            added_count += 1
            
    if added_count > 0:
        db.session.commit()
        print(f"Added {added_count} new departments.")
    else:
        print("All departments already exist.")
