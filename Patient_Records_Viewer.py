#!/usr/bin/env python3
"""
Hospital Management System - Patient Records HTML Viewer
Creates an interactive HTML page showing all patient records
"""

import sqlite3
import os
from datetime import datetime
import webbrowser
import sys

# Database file location
DB_FILE = os.path.expanduser("~/Documents/hospital.db")
HTML_FILE = os.path.join(os.path.dirname(__file__), "Patient_Records.html")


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


def get_statistics(records):
    """Calculate patient statistics"""
    if not records:
        return None
    
    total = len(records)
    male_count = sum(1 for r in records if r[3].upper() == 'M')
    female_count = sum(1 for r in records if r[3].upper() == 'F')
    
    blood_groups = {}
    for record in records:
        bg = record[5]
        blood_groups[bg] = blood_groups.get(bg, 0) + 1
    
    return {
        'total': total,
        'male': male_count,
        'female': female_count,
        'male_percent': male_count*100//total if total > 0 else 0,
        'female_percent': female_count*100//total if total > 0 else 0,
        'blood_groups': blood_groups
    }


def create_html_page(records):
    """Create HTML page with all patient records"""
    
    stats = get_statistics(records)
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>City Hospital - Patient Records</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #1a472a 0%, #2d5a3d 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            font-size: 1.1em;
            color: #b0e0d8;
        }}
        
        .timestamp {{
            text-align: center;
            color: #888;
            padding: 15px;
            background: #f5f5f5;
            font-size: 0.9em;
        }}
        
        .stats-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f9f9f9;
        }}
        
        .stat-card {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            border-left: 5px solid #1a472a;
        }}
        
        .stat-card h3 {{
            color: #1a472a;
            margin-bottom: 10px;
            font-size: 0.9em;
            text-transform: uppercase;
        }}
        
        .stat-card .value {{
            font-size: 2em;
            font-weight: bold;
            color: #2d5a3d;
        }}
        
        .stat-card .percentage {{
            font-size: 0.85em;
            color: #888;
            margin-top: 5px;
        }}
        
        .blood-groups {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
            gap: 10px;
            margin-top: 15px;
        }}
        
        .blood-group-item {{
            background: #f0f0f0;
            padding: 10px;
            border-radius: 5px;
            text-align: center;
            font-size: 0.85em;
        }}
        
        .blood-group-item .group {{
            font-weight: bold;
            color: #1a472a;
        }}
        
        .blood-group-item .count {{
            color: #888;
            font-size: 0.8em;
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .controls {{
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }}
        
        .btn {{
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 0.95em;
            transition: all 0.3s ease;
        }}
        
        .btn-primary {{
            background: #1a472a;
            color: white;
        }}
        
        .btn-primary:hover {{
            background: #2d5a3d;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(26, 71, 42, 0.3);
        }}
        
        .search-box {{
            flex: 1;
            min-width: 300px;
        }}
        
        .search-box input {{
            width: 100%;
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 0.95em;
            transition: border-color 0.3s;
        }}
        
        .search-box input:focus {{
            outline: none;
            border-color: #1a472a;
        }}
        
        .table-wrapper {{
            overflow-x: auto;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
        }}
        
        thead {{
            background: #1a472a;
            color: white;
            position: sticky;
            top: 0;
        }}
        
        th {{
            padding: 15px;
            text-align: left;
            font-weight: 600;
            font-size: 0.95em;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }}
        
        tbody tr:hover {{
            background: #f5f5f5;
        }}
        
        tbody tr:nth-child(even) {{
            background: #fafafa;
        }}
        
        .patient-id {{
            color: #1a472a;
            font-weight: 600;
        }}
        
        .date {{
            color: #888;
            font-size: 0.9em;
        }}
        
        .footer {{
            text-align: center;
            color: #888;
            padding: 20px;
            background: #f5f5f5;
            font-size: 0.9em;
        }}
        
        .no-data {{
            text-align: center;
            padding: 40px;
            color: #888;
        }}
        
        .no-data svg {{
            width: 80px;
            height: 80px;
            margin-bottom: 20px;
            opacity: 0.5;
        }}
        
        .export-info {{
            background: #e8f5e9;
            border-left: 4px solid #4caf50;
            padding: 15px;
            margin-bottom: 20px;
            border-radius: 5px;
            color: #2e7d32;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 CITY HOSPITAL</h1>
            <p>Patient Management System - All Records View</p>
        </div>
        
        <div class="timestamp">
            Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Total Records: {len(records)} patients
        </div>
        
        <div class="stats-container">
            <div class="stat-card">
                <h3>📊 Total Patients</h3>
                <div class="value">{stats['total']}</div>
            </div>
            
            <div class="stat-card">
                <h3>👥 Gender Distribution</h3>
                <div class="percentage">Male: {stats['male']} ({stats['male_percent']}%)</div>
                <div class="percentage">Female: {stats['female']} ({stats['female_percent']}%)</div>
            </div>
            
            <div class="stat-card">
                <h3>🩸 Blood Groups</h3>
                <div class="blood-groups">
"""
    
    # Add blood group items
    for bg, count in sorted(stats['blood_groups'].items()):
        html_content += f"""
                    <div class="blood-group-item">
                        <div class="group">{bg}</div>
                        <div class="count">{count} patients</div>
                    </div>
"""
    
    html_content += """
                </div>
            </div>
        </div>
        
        <div class="content">
            <div class="export-info">
                ✅ All patient records are displayed below. You can search, sort, or print this page.
            </div>
            
            <div class="controls">
                <div class="search-box">
                    <input type="text" id="searchInput" placeholder="🔍 Search by Name, Patient ID, or Phone..." onkeyup="filterTable()">
                </div>
                <button class="btn btn-primary" onclick="printPage()">🖨️ Print</button>
                <button class="btn btn-primary" onclick="exportCSV()">💾 Export CSV</button>
            </div>
            
            <div class="table-wrapper">
"""
    
    if records:
        html_content += """
                <table id="patientTable">
                    <thead>
                        <tr>
                            <th onclick="sortTable(0)">Patient ID</th>
                            <th onclick="sortTable(1)">Name</th>
                            <th onclick="sortTable(2)">Age</th>
                            <th onclick="sortTable(3)">Gender</th>
                            <th onclick="sortTable(4)">Phone</th>
                            <th onclick="sortTable(5)">Blood Group</th>
                            <th onclick="sortTable(6)">Registration Date</th>
                        </tr>
                    </thead>
                    <tbody>
"""
        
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
            
            html_content += f"""
                        <tr>
                            <td class="patient-id">{patient_id}</td>
                            <td>{name}</td>
                            <td>{age}</td>
                            <td>{gender}</td>
                            <td>{phone}</td>
                            <td>{bg}</td>
                            <td class="date">{reg_date_formatted}</td>
                        </tr>
"""
        
        html_content += """
                    </tbody>
                </table>
"""
    else:
        html_content += """
                <div class="no-data">
                    <h2>📭 No Patient Records Found</h2>
                    <p>Register some patients in the Hospital Management System first!</p>
                </div>
"""
    
    html_content += """
            </div>
        </div>
        
        <div class="footer">
            <p>City Hospital Management System | Patient Records Dashboard</p>
            <p style="margin-top: 10px; font-size: 0.85em; color: #999;">
                © 2026 City Hospital | All Rights Reserved
            </p>
        </div>
    </div>
    
    <script>
        function filterTable() {
            const input = document.getElementById("searchInput");
            const filter = input.value.toLowerCase();
            const table = document.getElementById("patientTable");
            const rows = table.getElementsByTagName("tr");
            
            for (let i = 1; i < rows.length; i++) {
                const row = rows[i];
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? "" : "none";
            }
        }
        
        function sortTable(columnIndex) {
            const table = document.getElementById("patientTable");
            const rows = Array.from(table.getElementsByTagName("tr")).slice(1);
            
            rows.sort((a, b) => {
                const aValue = a.cells[columnIndex].textContent;
                const bValue = b.cells[columnIndex].textContent;
                return aValue.localeCompare(bValue);
            });
            
            const tbody = table.getElementsByTagName("tbody")[0];
            rows.forEach(row => tbody.appendChild(row));
        }
        
        function printPage() {
            window.print();
        }
        
        function exportCSV() {
            const table = document.getElementById("patientTable");
            const rows = table.getElementsByTagName("tr");
            let csv = "Patient ID,Name,Age,Gender,Phone,Blood Group,Registration Date\\n";
            
            for (let i = 1; i < rows.length; i++) {
                const cells = rows[i].getElementsByTagName("td");
                let row = [];
                for (let j = 0; j < cells.length; j++) {
                    row.push('"' + cells[j].textContent.replace(/"/g, '""') + '"');
                }
                csv += row.join(",") + "\\n";
            }
            
            const link = document.createElement("a");
            link.href = "data:text/csv;charset=utf-8," + encodeURIComponent(csv);
            link.download = "Patient_Records_" + new Date().toISOString().split('T')[0] + ".csv";
            link.click();
        }
        
        // Highlight search terms on load
        document.addEventListener('DOMContentLoaded', function() {
            console.log('✅ Patient Records Dashboard Loaded');
            console.log('📊 Total Patients: {len(records)}');
        });
    </script>
</body>
</html>
"""
    
    return html_content


def main():
    """Main function"""
    print("\n" + "="*60)
    print("PATIENT RECORDS HTML VIEWER".center(60))
    print("="*60)
    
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
    
    print(f"✓ Loaded {len(records)} patient records")
    
    # Create HTML page
    print("\n🎨 Creating HTML page...")
    html_content = create_html_page(records)
    
    # Write to file
    try:
        with open(HTML_FILE, 'w') as f:
            f.write(html_content)
        print(f"✅ HTML file created: {HTML_FILE}")
    except Exception as e:
        print(f"❌ Error creating HTML file: {e}")
        return
    
    # Open in browser
    print("\n🌐 Opening in browser...")
    try:
        webbrowser.open('file://' + HTML_FILE)
        print("✅ Browser opened successfully!")
    except Exception as e:
        print(f"⚠️  Could not open browser automatically: {e}")
        print(f"You can manually open: {HTML_FILE}")
    
    print("\n" + "="*60)
    print("✨ Patient Records Viewer Ready!".center(60))
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
