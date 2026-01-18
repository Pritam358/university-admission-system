from app import app, db
from sqlalchemy import text

def update_schema():
    with app.app_context():
        try:
            # Add filename column to documents table
            with db.engine.connect() as conn:
                conn.execute(text("ALTER TABLE documents ADD COLUMN filename VARCHAR(255)"))
                conn.commit()
            print("Successfully added filename column to documents table.")
        except Exception as e:
            print(f"Error updating schema (column might already exist): {e}")

if __name__ == "__main__":
    update_schema()
