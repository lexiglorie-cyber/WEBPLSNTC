#!/usr/bin/env python
"""Fix database and setup 'ding' account"""
import sys
import os
os.chdir('web-tbmops')
sys.path.insert(0, '.')

from app import app, db, User, Student, Enrollment, BillingItem
from datetime import datetime
from werkzeug.security import generate_password_hash

with app.app_context():
    print("\n" + "="*70)
    print("🔧 DATABASE FIX SCRIPT - Setting up 'ding' account")
    print("="*70 + "\n")
    
    # Check if ding user exists
    user = User.query.filter_by(username='ding').first()
    
    if user:
        print(f"✅ User 'ding' already exists (id={user.id})")
        print(f"   - Username: {user.username}")
        print(f"   - Role: {user.role}")
    else:
        print("❌ User 'ding' not found, creating...")
        user = User(
            username='ding',
            password_hash=generate_password_hash('123'),
            role='student'
        )
        db.session.add(user)
        db.session.flush()
        print(f"✅ User 'ding' created (id={user.id})")
    
    # Check student record
    student = Student.query.filter_by(user_id=user.id).first()
    
    if student:
        print(f"✅ Student record exists for 'ding' (student_id={student.id})")
        print(f"   - Name: {student.name}")
        print(f"   - Course: {student.course}")
        print(f"   - Email: {student.email}")
    else:
        print("❌ No student record for 'ding', creating...")
        # Generate student ID
        student_count = Student.query.count() + 1
        student = Student(
            user_id=user.id,
            student_id=f"NL-2026-{str(student_count).zfill(4)}",
            name='Test User Ding',
            course='BS Computer Science',
            year_level='1st Year',
            email='ding@test.com'
        )
        db.session.add(student)
        db.session.flush()
        print(f"✅ Student record created (id={student.id}, student_id={student.student_id})")
    
    # Check enrollment record
    enrollment = Enrollment.query.filter_by(
        student_id=student.id,
        status='Enrolled'
    ).first()
    
    if enrollment:
        print(f"✅ Enrollment record exists for 'ding'")
        print(f"   - Status: {enrollment.status}")
        print(f"   - Date: {enrollment.date}")
    else:
        print("❌ No enrollment record for 'ding', creating...")
        enrollment = Enrollment(
            student_id=student.id,
            name='Test User Ding',
            course='BS Computer Science',
            date=datetime.now().date(),
            status='Enrolled'
        )
        db.session.add(enrollment)
        db.session.flush()
        print(f"✅ Enrollment record created with status='Enrolled'")
    
    # Check billing records
    billing_items = BillingItem.query.filter_by(student_id=student.id).all()
    if billing_items:
        print(f"✅ Found {len(billing_items)} billing items for 'ding'")
        for bill in billing_items[:3]:
            print(f"   - {bill.description}: ₱{bill.amount} (paid: {bill.amount_paid})")
    else:
        print("⚠️ No billing items for 'ding' - adding sample fees...")
        sample_fees = [
            ('Tuition Fee', 25000),
            ('Laboratory Fee', 5000),
            ('Registration Fee', 1500),
            ('Technology Fee', 2000),
        ]
        for desc, amount in sample_fees:
            bill = BillingItem(
                student_id=student.id,
                description=desc,
                amount=amount,
                amount_paid=0,
                due_date=datetime.now().date(),
                paid=False
            )
            db.session.add(bill)
        db.session.flush()
        print(f"✅ Added {len(sample_fees)} sample billing items")
    
    # Commit all changes
    try:
        db.session.commit()
        print("\n" + "="*70)
        print("✅✅✅ DATABASE FIX COMPLETE!")
        print("="*70)
        print("\n📝 Account Details:")
        print(f"   Username: ding")
        print(f"   Password: 123")
        print(f"   User ID: {user.id}")
        print(f"   Student ID: {student.student_id}")
        print(f"   Status: ENROLLED ✅")
        print("\n🎯 You can now log in with:")
        print("   URL: http://127.0.0.1:5000/login")
        print("   Username/Email: ding")
        print("   Password: 123")
        print("\n✅ You should be redirected directly to the dashboard!")
        print("="*70 + "\n")
    except Exception as e:
        db.session.rollback()
        print(f"\n❌ ERROR during commit: {e}")
        import traceback
        traceback.print_exc()
