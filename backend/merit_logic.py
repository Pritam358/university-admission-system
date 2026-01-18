from models import db, Applicant

def generate_merit_list():
    # Fetch all applicants
    applicants = Applicant.query.all()
    
    # Sort applicants:
    # 1. Entrance Score (descending)
    # 2. Board Marks (descending)
    # 3. DOB (ascending - older candidates have smaller dates)
    
    sorted_applicants = sorted(
        applicants,
        key=lambda x: (x.entrance_score, x.board_marks, -x.dob.toordinal()),
        reverse=True
    )
    
    # Update ranks
    for index, applicant in enumerate(sorted_applicants):
        applicant.rank = index + 1
    
    db.session.commit()
    print("Merit list generated successfully.")
    return sorted_applicants
