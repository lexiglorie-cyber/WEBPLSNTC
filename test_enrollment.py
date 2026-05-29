#!/usr/bin/env python
"""Test script to add enrollment for testuser2026"""
import sys
import os
os.chdir('web-tbmops')
sys.path.insert(0, '.')

from app import app, db, User, Student, Enrollment
from datetime import datetime

with app.app_context():
    # Get testuser2026
    user = User.query.filter_by(username='testuser2026').first()
    if user:
        print(f"Found user: {user.username} (id={user.id})")
        
        # Get student
        student = Student.query.filter_by(user_id=user.id).first()
        if student:
            print(f"Found student: {student.name} (id={student.id})")
            
            # Create enrollment
            existing_enrollment = Enrollment.query.filter_by(student_id=student.id).first()
            if not existing_enrollment:
                enrollment = Enrollment(
                    student_id=student.id,
                    name='John M Doe',
                    course='BS Computer Science',
                    date=datetime.now().date(),
                    status='Enrolled'
                )
                db.session.add(enrollment)
                db.session.commit()
                print(f"✅ Enrollment created: status={enrollment.status}")
            else:
                print(f"⚠️ Enrollment already exists: status={existing_enrollment.status}")
        else:
            print("❌ Student not found")
    else:
        print("❌ User not found")
