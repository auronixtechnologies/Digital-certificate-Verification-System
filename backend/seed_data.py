"""
Seed data for Digital Certificate Verification System
Generates realistic test data for end-to-end testing
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, create_tables
from app.models.certificate import Institution, Certificate, Recipient, VerificationLog
from datetime import date, timedelta, datetime
import hashlib
import random

# Sample data
INSTITUTIONS = [
    {
        "name": "Indian Institute of Technology Delhi",
        "email": "admin@iitdelhi.ac.in",
        "description": "Premier Technical Institution",
        "website": "https://iitdelhi.ac.in",
        "phone": "+91-11-2659-1234",
        "location": "New Delhi, India",
        "registration_number": "INST-IIT-001"
    },
    {
        "name": "Manipal University",
        "email": "certificates@manipal.edu",
        "description": "Leading Private University",
        "website": "https://manipal.edu",
        "phone": "+91-820-292-5000",
        "location": "Karnataka, India",
        "registration_number": "INST-MU-001"
    },
    {
        "name": "Delhi University",
        "email": "admin@du.ac.in",
        "description": "Established Public University",
        "website": "https://du.ac.in",
        "phone": "+91-11-2737-1234",
        "location": "New Delhi, India",
        "registration_number": "INST-DU-001"
    }
]

COURSE_DETAILS = [
    {
        "title": "Bachelor of Technology (Computer Science)",
        "course_code": "BTech-CS",
        "duration": "4 years",
        "skills": "Python, Java, Web Development, Databases, Cloud Computing"
    },
    {
        "title": "Bachelor of Technology (Mechanical Engineering)",
        "course_code": "BTech-ME",
        "duration": "4 years",
        "skills": "CAD, Thermodynamics, Manufacturing, Robotics"
    },
    {
        "title": "Master of Science (Data Science)",
        "course_code": "MSc-DS",
        "duration": "2 years",
        "skills": "Machine Learning, Statistics, Big Data, Python, R"
    },
    {
        "title": "Master of Business Administration",
        "course_code": "MBA",
        "duration": "2 years",
        "skills": "Management, Finance, HR, Strategy"
    },
    {
        "title": "Bachelor of Science (Information Technology)",
        "course_code": "BSc-IT",
        "duration": "3 years",
        "skills": "Web Development, Mobile Apps, Cloud, Core Java"
    }
]

FIRST_NAMES = [
    "Arjun", "Priya", "Rohit", "Anjali", "Aditya", "Neha", "Vikram", "Shreya",
    "Rajeev", "Pooja", "Sameer", "Divya", "Nikhil", "Anaya", "Abhishek", "Richa"
]

LAST_NAMES = [
    "Sharma", "Patel", "Singh", "Gupta", "Verma", "Kumar", "Reddy", "Nair",
    "Iyer", "Kapoor", "Malhotra", "Chopra", "Desai", "Bhat", "Rao", "Joshi"
]

DEPARTMENTS = [
    "Computer Science", "Mechanical Engineering", "Electrical Engineering",
    "Civil Engineering", "Information Technology", "Electronics", "Biotechnology"
]


def generate_certificate_hash(cert_num: str, inst_id: int):
    """Generate SHA256 hash for certificate"""
    data = f"{cert_num}:{inst_id}:{datetime.utcnow().isoformat()}"
    return hashlib.sha256(data.encode()).hexdigest()


def seed_database():
    """Populate database with sample data"""
    db = SessionLocal()
    
    try:
        # Create tables
        create_tables()
        print("✓ Database tables created")
        
        # Check if data already exists
        if db.query(Institution).first():
            print("✗ Database already seeded. Skipping...")
            return
        
        # Seed Institutions
        print("\n📚 Seeding Institutions...")
        institutions = []
        for inst_data in INSTITUTIONS:
            institution = Institution(**inst_data, logo_url="https://via.placeholder.com/200")
            db.add(institution)
            institutions.append(institution)
        
        db.commit()
        print(f"✓ Created {len(institutions)} institutions")
        
        # Seed Certificates
        print("\n📜 Seeding Certificates...")
        certificates = []
        cert_count = 0
        
        for inst in institutions:
            num_certs = random.randint(10, 15)
            
            for i in range(num_certs):
                course = random.choice(COURSE_DETAILS)
                issue_date = date.today() - timedelta(days=random.randint(30, 365))
                expiry_date = issue_date + timedelta(days=365*4)  # 4 years validity
                
                cert_number = f"CERT-{inst.id:02d}-{cert_count + 2024:04d}"
                cert_hash = generate_certificate_hash(cert_number, inst.id)
                
                certificate = Certificate(
                    certificate_number=cert_number,
                    title=course["title"],
                    description=f"Successfully completed {course['title']}",
                    institution_id=inst.id,
                    certificate_hash=cert_hash,
                    issue_date=issue_date,
                    expiry_date=expiry_date,
                    grade=random.choice(['A', 'A+', 'B', 'B+']),
                    score=f"{random.randint(75, 98)}%",
                    course_name=course["title"],
                    course_code=course["course_code"],
                    duration=course["duration"],
                    skills_covered=course["skills"],
                    is_expired=expiry_date < date.today()
                )
                
                db.add(certificate)
                certificates.append(certificate)
                cert_count += 1
        
        db.commit()
        print(f"✓ Created {len(certificates)} certificates")
        
        # Seed Recipients
        print("\n👥 Seeding Recipients...")
        recipients_list = []
        recipient_count = 0
        used_emails = set()  # Track used emails for uniqueness
        
        for cert in certificates:
            num_recipients = random.randint(1, 3)
            
            for i in range(num_recipients):
                first_name = random.choice(FIRST_NAMES)
                last_name = random.choice(LAST_NAMES)
                registration_num = f"REG{random.randint(1000, 9999)}"
                roll_num = f"ROLL{random.randint(100, 999)}"
                batch_year = random.randint(2020, 2024)
                
                # Generate unique email
                email_base = f"{first_name.lower()}.{last_name.lower()}"
                email = f"{email_base}@student.edu"
                counter = 1
                while email in used_emails:
                    email = f"{email_base}{counter}@student.edu"
                    counter += 1
                used_emails.add(email)
                
                recipient = Recipient(
                    certificate_id=cert.id,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    phone=f"+91-{random.randint(8000000000, 9999999999)}",
                    registration_number=registration_num,
                    roll_number=roll_num,
                    department=random.choice(DEPARTMENTS),
                    batch_year=batch_year,
                    date_of_birth=date(batch_year - 22, random.randint(1, 12), random.randint(1, 28)),
                    address=f"{random.randint(1, 500)} College Street, City",
                    is_verified=random.choice([True, True, False])  # 2/3 probability of verified
                )
                
                db.add(recipient)
                recipients_list.append(recipient)
                recipient_count += 1
        
        db.commit()
        print(f"✓ Created {recipient_count} recipients")
        
        # Seed Verification Logs
        print("\n🔍 Seeding Verification Logs...")
        verification_count = 0
        
        for cert in certificates:
            num_verifications = random.randint(0, 5)
            
            for i in range(num_verifications):
                verification_methods = ["hash", "certificate_number", "manual", "qr_code"]
                
                log = VerificationLog(
                    certificate_id=cert.id,
                    verifier_ip=f"192.168.{random.randint(0, 255)}.{random.randint(1, 255)}",
                    verifier_email=f"verifier{random.randint(1, 100)}@example.com",
                    verification_method=random.choice(verification_methods),
                    is_valid=random.choice([True, True, True, False])  # 75% valid
                )
                
                db.add(log)
                verification_count += 1
        
        db.commit()
        print(f"✓ Created {verification_count} verification logs")
        
        # Print Statistics
        print("\n" + "="*50)
        print("📊 DATABASE SEEDING COMPLETE")
        print("="*50)
        print(f"Institutions: {db.query(Institution).count()}")
        print(f"Certificates: {db.query(Certificate).count()}")
        print(f"Recipients: {db.query(Recipient).count()}")
        print(f"Verification Logs: {db.query(VerificationLog).count()}")
        print("="*50 + "\n")
        
        db.close()
        
    except Exception as e:
        db.rollback()
        print(f"✗ Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("🚀 Starting database seeding...\n")
    seed_database()
    print("✓ Database seeding completed successfully!")
