from app import app, db
from models import Applicant, Document, Department

def reset_database():
    with app.app_context():
        try:
            # Delete all documents
            num_docs = Document.query.delete()
            print(f"Deleted {num_docs} documents.")

            # Delete all applicants
            num_apps = Applicant.query.delete()
            print(f"Deleted {num_apps} applicants.")

            # Reset department filled seats to 0
            departments = Department.query.all()
            for dept in departments:
                dept.filled_seats = 0
            
            db.session.commit()
            print("Reset all department seat counts to 0.")
            print("Database reset successfully! All student data has been wiped.")
        except Exception as e:
            db.session.rollback()
            print(f"Error resetting database: {e}")

if __name__ == "__main__":
    reset_database()
