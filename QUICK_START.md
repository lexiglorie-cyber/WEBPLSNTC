# QUICK START GUIDE - Student Billing System

## 🚀 System Status
✅ **FULLY OPERATIONAL**
- Database: Fresh initialization complete
- Server: Running on http://127.0.0.1:5000
- All fixes applied and tested

---

## 📝 LOGIN CREDENTIALS

### Admin Account
- **Username:** admin
- **Password:** admin123
- **Role:** Administrator

### Sample Student Accounts (Auto-created)
1. **Username:** NL-2026-001
   - **Password:** 123456
   - **Name:** Aileen Garcia
   - **Course:** BS Information Technology

2. **Username:** NL-2026-002
   - **Password:** 123456
   - **Name:** Juan dela Cruz
   - **Course:** BS Computer Science

---

## 📱 HOW TO ACCESS STUDENT BILLING

### Step 1: Login
1. Open http://127.0.0.1:5000
2. Click "Login"
3. Enter student credentials (e.g., NL-2026-001 / 123456)
4. Click "Login"

### Step 2: Go to Student Dashboard
1. After login, you'll see the dashboard
2. Click "Student Billing" in the menu

### Step 3: View Billing Information
You'll see:
- ✅ Student personal information
- ✅ Billing summary (Total, Paid, Balance, Status)
- ✅ Itemized billing charges
- ✅ Payment submission form
- ✅ Payment history

---

## 💳 HOW TO SUBMIT A PAYMENT

1. **Scroll to "Submit Payment" section**
2. **Select Payment Type:**
   - Tuition Fee
   - Registration Fee
   - Miscellaneous Fee
   - Laboratory Fee
   - Exam Fee
   - Other Charges

3. **Select Payment Method:**
   - Cash (On-site)
   - GCash
   - Bank Transfer
   - Credit/Debit Card

4. **Enter Amount:**
   - Minimum: ₱1.00
   - Maximum: Your outstanding balance
   - Example: If balance is ₱15,000, you can pay 1-15,000

5. **Click "Submit Payment"**

6. **View Receipt:**
   - Receipt automatically appears
   - Shows all transaction details
   - Click "Print Receipt" to print

---

## 📋 RECEIPT DETAILS DISPLAYED

The official receipt shows:
- Receipt Number (NTC-timestamp)
- Student Name
- Student ID
- Program/Course
- Payment For (type)
- Payment Method
- Amount Paid
- Date & Time
- Authorized Signature

---

## 📊 PAYMENT HISTORY FEATURES

The Payment History table displays:
- **Receipt No.** - Unique transaction ID
- **Payment For** - Type of payment
- **Method** - How payment was made
- **Amount** - Payment amount in ₱
- **Date** - When payment was made

All records are sorted by date (newest first).

---

## 🎯 BILLING SUMMARY INDICATORS

### Status Colors
- 🟢 **GREEN** = Fully Paid
- 🟠 **ORANGE** = Partial (Some payment received)
- 🔴 **RED** = Unpaid

### Summary Boxes Show
1. **Total Assessment** - All charges combined
2. **Total Paid** - Amount already paid
3. **Outstanding Balance** - Still owed
4. **Payment Status** - Current payment state

---

## ⚙️ TECHNICAL DETAILS

### Database Tables Created
- User (Login credentials)
- Student (Student information)
- BillingItem (Charges)
- Payment (Transactions) ✅
- Guardian (Parent/Guardian info)
- Enrollment (Enrollment records)
- Notification (System notifications)

### Key Calculations
**Balance = Total Amount - Total Paid**

Where:
- Total Amount = Sum of all billing items
- Total Paid = Sum of all payments

### Receipt Number Format
`NTC-YYYYMMDDHHMMSS`

Example: `NTC-20260424153045`

---

## 🖨️ PRINT RECEIPT

**How to Print:**
1. Make a payment
2. Scroll to "Payment Receipt" section
3. Click "🖨️ Print Receipt" button
4. Browser print dialog opens
5. Select your printer
6. Click Print

**What Gets Printed:**
- Full receipt with all details
- School header and address
- Transaction information
- Authorized signature line

---

## 🔒 SECURITY FEATURES

✅ Session-based authentication
✅ Password encryption (Werkzeug)
✅ User role verification
✅ Student can only see their own billing
✅ Amount validation (prevents overpayment)
✅ Unique receipt numbers

---

## 📱 RESPONSIVE DESIGN

**Works on:**
- ✅ Desktop (1400px+)
- ✅ Tablet (768px - 1024px)
- ✅ Mobile (< 768px)

**Features scale based on screen size**

---

## 🎨 UI FEATURES

- **Gradient backgrounds** - Purple theme (#7b2cbf)
- **Smooth animations** - Hover effects on buttons
- **Color coding** - Status indicators
- **Professional layout** - Card-based design
- **Empty states** - Helpful messages when no data

---

## 🐛 TROUBLESHOOTING

### Issue: "Session expired"
- **Solution:** Login again

### Issue: No billing items showing
- **Solution:** Check if billing items exist in database
- **Admin:** Can add items via admin panel

### Issue: Receipt not appearing
- **Solution:** Make sure payment amount is > 0
- **Check:** Payment was successfully submitted

### Issue: Page looks broken
- **Solution:** Clear browser cache (Ctrl+F5)
- **Try:** Different browser

---

## 📞 SUPPORT

### Common Actions:
- **View billing:** Go to Student Billing page
- **Make payment:** Fill form and click Submit
- **Print receipt:** Click Print Receipt button
- **Check history:** Scroll to Payment History
- **Update profile:** Go to Student Settings

---

## ✅ FEATURES CHECKLIST

All capstone objectives implemented:

**Billing Module:**
- ✅ Calculates fees
- ✅ Shows billing statements
- ✅ Tracks balances

**Payment Module:**
- ✅ Records transactions
- ✅ Tracks payment status
- ✅ Maintains history

**Receipt Module:**
- ✅ Generates receipts
- ✅ Displays details
- ✅ Allows printing

**Guardian Portal (Separate feature):**
- ✅ Can view student info
- ✅ Can view billing
- ✅ Can make payments

---

## 🔄 PAYMENT FLOW

```
Student Login
    ↓
View Dashboard
    ↓
Click Student Billing
    ↓
View Billing Summary
    ↓
Select Payment Details
    ↓
Submit Payment
    ↓
System Records Payment ✅
    ↓
Receipt Generated & Displayed
    ↓
Can Print Receipt
    ↓
Payment Appears in History
    ↓
Balance Updated ✅
```

---

## 📊 SYSTEM ARCHITECTURE

```
Flask Backend (app.py)
    ↓
SQLAlchemy ORM ← → SQLite Database
    ↓
Jinja2 Templates ← → HTML/CSS/JS
    ↓
Student Browser
```

---

## 🎓 CAPSTONE PROJECT REFERENCE

**System Name:** Web-Based Online Enrollment and Tuition Payment Monitoring System with Shareable Guardian Access Portal

**Client:** Northlink Technological College Inc.

**Purpose:** Improve efficiency, accessibility, and transparency of enrollment and financial transactions

**Version:** 1.0

**Date:** May 2026

---

**Last Updated:** April 24, 2026
**Status:** ✅ Production Ready
