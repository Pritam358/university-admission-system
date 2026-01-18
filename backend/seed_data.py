from app import app, db
from models import Applicant
from datetime import date

def seed_data():
    with app.app_context():
        # Clear existing non-admin data if needed, or just append
        # For now, we just add new ones
        
        applicants = [
            Applicant(
                application_id="APP-SAMPLE-001",
                name="Aarav Gupta",
                email="aarav.g@example.com",
                phone="9876543210",
                dob=date(2005, 5, 15),
                gender="Male",
                address="123 Palm Grove, Mumbai",
                password="password123",
                level_of_study="Undergraduate",
                entrance_score=185,
                board_marks=95.5,
                prev_institution="Mumbai High School",
                passing_year=2023,
                rank=None,
                preferred_department="Computer Science (CSE)",
                second_preference="AI & Data Science",
                intake="Fall 2026",
                status="Pending"
            ),
            Applicant(
                application_id="APP-SAMPLE-002",
                name="Priya Sharma",
                email="priya.s@example.com",
                phone="8765432109",
                dob=date(2005, 8, 22),
                gender="Female",
                address="456 Lake View, Bangalore",
                level_of_study="Undergraduate",
                entrance_score=172,
                board_marks=92.0,
                prev_institution="National Public School",
                passing_year=2023,
                rank=None,
                preferred_department="BioTechnology",
                second_preference="Chemical Eng.",
                intake="Fall 2026",
                status="Pending"
            ),
             Applicant(
                application_id="APP-SAMPLE-003",
                name="Rohan Mehta",
                email="rohan.m@example.com",
                phone="7654321098",
                dob=date(2004, 11, 10),
                gender="Male",
                address="789 Civil Lines, Delhi",
                level_of_study="Undergraduate",
                entrance_score=160,
                board_marks=88.5,
                prev_institution="Delhi Public School",
                passing_year=2023,
                rank=None,
                preferred_department="Mechanical Eng.",
                second_preference="Civil Engineering",
                intake="Fall 2026",
                status="Pending"
            )
        ]

        for app_obj in applicants:
            # Check if email exists to avoid duplicates
            if not Applicant.query.filter_by(email=app_obj.email).first():
                db.session.add(app_obj)
                print(f"Added {app_obj.name}")
            else:
                print(f"Skipped {app_obj.name} (already exists)")
        
        db.session.commit()
        print("Database seeded with sample applicants!")

if __name__ == "__main__":
    seed_data()
