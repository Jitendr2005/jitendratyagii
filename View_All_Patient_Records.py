#!/usr/bin/env python3
"""
Hospital Management System - View All Patient Records
Displays all patient records in a formatted table and exports to CSV
"""

import sqlite3
import os
from datetime import datetime
import csv

# Database file location
DB_FILE = os.path.expanduser("~/Documents/hospital.db")
EXPORT_FILE = os.path.join(os.path.dirname(__file__), "All_Patient_Records.csv")


def get_all_patients():
    """Fetch all patient records from database"""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM patients ORDER BY registration_date DESC")
        records = cursor.fetchall()
        
        conn.close()
        return records
    except Exception as e:
        print(f"❌ Error reading database: {e}")
        return []


def display_records_formatted(records):
    """Display records in a nicely formatted table"""
    if not records:
        print("\n📭 No patient records found in database.")
        return
    
    print("\n" + "="*120)
    print("CITY HOSPITAL - ALL PATIENT RECORDS".center(120))
    print("="*120)
    print(f"\nTotal Patients: {len(records)}")
    print(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Header
    print(f"{'Patient ID':<12} | {'Name':<20} | {'Age':<5} | {'Gender':<7} | {'Phone':<12} | {'Blood Group':<12} | {'Registration Date':<20}")
    print("-"*120)
    
    # Data rows
    for i, record in enumerate(records, 1):
        patient_id, name, age, gender, phone, bg, reg_date = record
        
        # Format registration date
        if reg_date:
            try:
                reg_date_obj = datetime.fromisoformat(reg_date)
                reg_date_formatted = reg_date_obj.strftime('%Y-%m-%d %H:%M:%S')
            except:
                reg_date_formatted = reg_date
        else:
            reg_date_formatted = "N/A"
        
        print(f"{patient_id:<12} | {name:<20} | {age:<5} | {gender:<7} | {phone:<12} | {bg:<12} | {reg_date_formatted:<20}")
    
    print("-"*120)
    print(f"Total Records: {len(records)}".center(120))
    print("="*120 + "\n")


def export_to_csv(records):
    """Export records to CSV file"""
    if not records:
        print("No records to export.")
        return False
    
    try:
        with open(EXPORT_FILE, 'w', newline='') as csvfile:
            fieldnames = ['Patient ID', 'Name', 'Age', 'Gender', 'Phone', 'Blood Group', 'Registration Date']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write data rows
            for record in records:
                patient_id, name, age, gender, phone, bg, reg_date = record
                
                # Format registration date
                if reg_date:
                    try:
                        reg_date_obj = datetime.fromisoformat(reg_date)
                        reg_date_formatted = reg_date_obj.strftime('%Y-%m-%d %H:%M:%S')
                    except:
                        reg_date_formatted = reg_date
                else:
                    reg_date_formatted = "N/A"
                
                writer.writerow({
                    'Patient ID': patient_id,
                    'Name': name,
                    'Age': age,
                    'Gender': gender,
                    'Phone': phone,
                    'Blood Group': bg,
                    'Registration Date': reg_date_formatted
                })
        
        return True
    except Exception as e:
        print(f"❌ Error exporting to CSV: {e}")
        return False


def display_statistics(records):
    """Display patient statistics"""
    if not records:
        return
    
    print("\n📊 PATIENT STATISTICS")
    print("-" * 50)
    
    total = len(records)
    print(f"Total Patients: {total}")
    
    # Gender breakdown
    male_count = sum(1 for r in records if r[3].upper() == 'M')
    female_count = sum(1 for r in records if r[3].upper() == 'F')
    print(f"Male: {male_count} ({male_count*100//total if total > 0 else 0}%)")
    print(f"Female: {female_count} ({female_count*100//total if total > 0 else 0}%)")
    
    # Blood group breakdown
    blood_groups = {}
    for record in records:
        bg = record[5]
        blood_groups[bg] = blood_groups.get(bg, 0) + 1
    
    print(f"\nBlood Groups Distribution:")
    for bg, count in sorted(blood_groups.items()):
        print(f"  {bg}: {count} ({count*100//total if total > 0 else 0}%)")
    
    print("-" * 50 + "\n")


def main():
    """Main function"""
    print("\n" + "="*50)
    print("HOSPITAL PATIENT RECORDS VIEWER".center(50))
    print("="*50)
    
    # Check if database exists
    if not os.path.exists(DB_FILE):
        print("\n❌ Database file not found!")
        print(f"Expected location: {DB_FILE}")
        print("\nPlease run Hospital_Management_Pro.py first to create the database.")
        return
    
    print(f"\n✓ Database found: {DB_FILE}")
    
    # Get all records
    print("\n📥 Loading patient records...")
    records = get_all_patients()
    
    if not records:
        print("📭 No patient records found in database.")
        print("\nRegister some patients in the Hospital Management System first!")
        return
    
    # Display records
    display_records_formatted(records)
    
    # Display statistics
    display_statistics(records)
    
    # Offer to export
    print("💾 Exporting to CSV...")
    if export_to_csv(records):
        print(f"✅ Successfully exported to: {EXPORT_FILE}")
        print("\nYou can now open the CSV file in Excel, Google Sheets, or any spreadsheet application!")
    else:
        print("❌ Failed to export to CSV")
    
    print("\n" + "="*50)
    print("\n✨ Press Enter to exit...")
    input()


if __name__ == "__main__":
    main()
