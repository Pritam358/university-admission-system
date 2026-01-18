
def send_email_mock(email, subject, body):
    print(f"\n--- MOCK EMAIL SENT ---")
    print(f"To: {email}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    print(f"------------------------\n")

def notify_application_received(email, name, application_id):
    subject = "Application Received - Pritam University"
    body = f"Dear {name},\n\nYour application (ID: {application_id}) has been successfully received. \n\nYour login credentials are:\nEmail: {email}\nPassword: password@123\n\nPlease log in to the portal to track your status.\n\nBest regards,\nAdmissions Team"
    send_email_mock(email, subject, body)

def notify_seat_allocated(email, name, department):
    subject = "Seat Allocation - Pritam University"
    body = f"Congratulations {name}!\n\nYou have been allocated a seat in the {department} department. Please log in to the portal to confirm your admission.\n\nBest regards,\nAdmissions Team"
    send_email_mock(email, subject, body)

def notify_waiting_list(email, name):
    subject = "Admission Status - Pritam University"
    body = f"Dear {name},\n\nWe have completed the seat allocation process. Currently, you are on the waiting list. We will notify you if a seat becomes available.\n\nBest regards,\nAdmissions Team"
    send_email_mock(email, subject, body)

def notify_document_status_update(email, name, document_type, status):
    subject = f"Document Status Update - {document_type}"
    body = f"Dear {name},\n\nYour {document_type} has been {status}. Please check the portal for more details.\n\nBest regards,\nAdmissions Team"
    send_email_mock(email, subject, body)
