from models import db, Applicant, Department
from email_mock import notify_seat_allocated, notify_waiting_list

def allocate_seats():
    # Fetch all departments
    departments = Department.query.all()
    dept_seats = {v.department_name: v for v in departments}
    
    # Fetch all applicants sorted by rank
    # Applicants without a rank (newly applied) will be at the end if rank is NULL
    applicants = Applicant.query.filter(Applicant.rank.isnot(None)).order_by(Applicant.rank).all()
    
    for applicant in applicants:
        # If already confirmed or rejected, skip
        if applicant.status in ['Confirmed', 'Rejected']:
            continue
            
        pref_dept_name = applicant.preferred_department
        
        # Check if department exists (it should based on frontend options)
        # Note: Frontend names might slightly differ from DB names (e.g. 'B.Tech Computer Science' vs 'Computer Science (CSE)')
        # We'll do a simple mapping or fuzzy match if needed, but for now exact or partial match.
        
        dept = None
        for name, d in dept_seats.items():
            if pref_dept_name in name or name in pref_dept_name:
                dept = d
                break
        
        if dept and dept.filled_seats < dept.total_seats:
            applicant.allocated_department = dept.department_name
            applicant.status = 'Confirmed'
            dept.filled_seats += 1
            notify_seat_allocated(applicant.email, applicant.name, dept.department_name)
        else:
            applicant.status = 'Waiting List'
            notify_waiting_list(applicant.email, applicant.name)
            
    db.session.commit()
    print("Seat allocation process completed.")
