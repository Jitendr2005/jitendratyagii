import tkinter as tk
from tkinter import messagebox, Frame, Label, Button, Entry, scrolledtext, ttk
import random
import datetime
import sqlite3
import os

# SQLite Database
DB_FILE = os.path.expanduser("~/Documents/hospital.db")

class HospitalApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("City Hospital Management System")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Color scheme - Hospital themed
        self.PRIMARY_COLOR = "#1a472a"      # Dark green
        self.SECONDARY_COLOR = "#2d5a3d"    # Medium green
        self.ACCENT_COLOR = "#ff6b6b"       # Red accent
        self.LIGHT_COLOR = "#f0f0f0"        # Light gray
        self.WHITE = "#ffffff"
        
        self.root.configure(bg=self.LIGHT_COLOR)
        
        # Initialize database
        self.init_database()
        
        # Setup GUI
        self.setup_main_gui()
    
    def init_database(self):
        """Initialize SQLite database with organized schema"""
        try:
            self.conn = sqlite3.connect(DB_FILE)
            self.cursor = self.conn.cursor()
            
            # Enable foreign keys
            self.cursor.execute("PRAGMA foreign_keys = ON")
            
            # Create departments table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS departments (
                    dept_id INTEGER PRIMARY KEY,
                    name TEXT UNIQUE NOT NULL,
                    description TEXT
                )
            """)
            
            # Create doctors table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS doctors (
                    doc_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    specialty TEXT NOT NULL,
                    dept_id INTEGER NOT NULL,
                    room_no INTEGER UNIQUE NOT NULL,
                    phone TEXT,
                    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                )
            """)
            
            # Create services table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS services (
                    service_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    room_no INTEGER UNIQUE NOT NULL,
                    description TEXT
                )
            """)
            
            # Create patients table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    idno TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age TEXT NOT NULL,
                    gender TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    bg TEXT NOT NULL,
                    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create appointments table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS appointments (
                    appt_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    patient_id TEXT NOT NULL,
                    doc_id INTEGER NOT NULL,
                    dept_id INTEGER NOT NULL,
                    appointment_date DATE NOT NULL,
                    appointment_no INTEGER UNIQUE NOT NULL,
                    status TEXT DEFAULT 'Scheduled',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (patient_id) REFERENCES patients(idno),
                    FOREIGN KEY (doc_id) REFERENCES doctors(doc_id),
                    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                )
            """)
            
            self.conn.commit()
            
            # Populate initial data
            self.populate_initial_data()
            
        except Exception as err:
            messagebox.showerror("Database Error", f"Error: {err}")
    
    def populate_initial_data(self):
        """Populate database with initial departments, doctors, and services"""
        try:
            # Check if data already exists
            self.cursor.execute("SELECT COUNT(*) FROM departments")
            if self.cursor.fetchone()[0] > 0:
                return
            
            # Insert departments
            departments = [
                (1, "Cardiology", "Heart and cardiovascular diseases"),
                (2, "Rheumatology", "Rheumatic and autoimmune diseases"),
                (3, "Psychiatry", "Mental health and psychiatric disorders"),
                (4, "Neurology", "Nervous system disorders"),
                (5, "Otolaryngology", "Ear, nose, and throat"),
                (6, "Emergency", "Emergency and critical care")
            ]
            
            self.cursor.executemany(
                "INSERT OR IGNORE INTO departments (dept_id, name, description) VALUES (?, ?, ?)",
                departments
            )
            
            # Insert doctors
            doctors = [
                ("Dr. Varun", "Cardiologist", 1, 201, "9876543210"),
                ("Dr. Hrithik", "Cardiologist", 1, 202, "9876543211"),
                ("Dr. Salman", "Psychiatrist", 3, 203, "9876543212"),
                ("Dr. Shahrukh", "Psychiatrist", 3, 204, "9876543213"),
                ("Dr. Akshay", "Otolaryngologist", 5, 205, "9876543214"),
                ("Dr. Amir", "Otolaryngologist", 5, 206, "9876543215"),
                ("Dr. Sidharth", "Rheumatologist", 2, 207, "9876543216"),
                ("Dr. Abhishek", "Rheumatologist", 2, 208, "9876543217"),
                ("Dr. Ajay", "Neurologist", 4, 209, "9876543218"),
                ("Dr. Ranveer", "Neurologist", 4, 200, "9876543219"),
                ("Dr. Irfan", "Emergency Specialist", 6, 401, "9876543220"),
                ("Dr. John", "Emergency Specialist", 6, 402, "9876543221"),
                ("Dr. Sanjay", "Emergency Specialist", 6, 403, "9876543222"),
                ("Dr. Shahid", "Emergency Specialist", 6, 404, "9876543223")
            ]
            
            self.cursor.executemany(
                "INSERT INTO doctors (name, specialty, dept_id, room_no, phone) VALUES (?, ?, ?, ?, ?)",
                doctors
            )
            
            # Insert services
            services = [
                ("X-Ray", 101, "Radiography services"),
                ("MRI", 102, "Magnetic resonance imaging"),
                ("CT Scan", 103, "Computerized tomography"),
                ("Endoscopy", 104, "Internal organ visualization"),
                ("Dialysis", 105, "Kidney dialysis treatment"),
                ("Ultrasound", 301, "Ultrasound imaging"),
                ("EEG", 302, "Electroencephalography"),
                ("ENMG", 303, "Electromyography"),
                ("ECG", 304, "Electrocardiography")
            ]
            
            self.cursor.executemany(
                "INSERT INTO services (name, room_no, description) VALUES (?, ?, ?)",
                services
            )
            
            self.conn.commit()
            
        except Exception as err:
            messagebox.showerror("Database Error", f"Error populating data: {err}")
    
    def setup_main_gui(self):
        """Setup professional hospital-themed main GUI"""
        
        # Header Frame
        header_frame = Frame(self.root, bg=self.PRIMARY_COLOR, height=120)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Hospital Icon/Title
        title_label = Label(header_frame, text="🏥", font=("Arial", 60), bg=self.PRIMARY_COLOR, fg=self.WHITE)
        title_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Title and Subtitle
        title_text_frame = Frame(header_frame, bg=self.PRIMARY_COLOR)
        title_text_frame.pack(side=tk.LEFT, padx=20, pady=20)
        
        main_title = Label(title_text_frame, text="CITY HOSPITAL", 
                          font=("Arial", 32, "bold"), bg=self.PRIMARY_COLOR, fg=self.WHITE)
        main_title.pack(anchor='w')
        
        subtitle = Label(title_text_frame, text="Patient Management System", 
                        font=("Arial", 12), bg=self.PRIMARY_COLOR, fg="#b0e0d8")
        subtitle.pack(anchor='w')
        
        # Main content frame
        main_frame = Frame(self.root, bg=self.LIGHT_COLOR)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Welcome section
        welcome_label = Label(main_frame, text="Welcome to Hospital Management System", 
                             font=("Arial", 16, "bold"), bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR)
        welcome_label.pack(pady=(0, 20))
        
        # Buttons grid - organized in a professional layout
        buttons_frame = Frame(main_frame, bg=self.LIGHT_COLOR)
        buttons_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Button specifications: use emoji only on the button with a separate
        # description label below. this avoids newline wrapping which caused
        # buttons to expand/appear distorted on some platforms.
        buttons = [
            {
                "text": "👥",
                "desc": "Registration",
                "command": self.open_registration,
                "row": 0, "col": 0
            },
            {
                "text": "📅",
                "desc": "Book Appointment",
                "command": self.open_appointment,
                "row": 0, "col": 1
            },
            {
                "text": "👨‍⚕️",
                "desc": "Doctors List",
                "command": self.open_doctors,
                "row": 0, "col": 2
            },
            {
                "text": "🏥",
                "desc": "Services",
                "command": self.open_services,
                "row": 1, "col": 0
            },
            {
                "text": "📋",
                "desc": "Appointments",
                "command": self.view_appointments,
                "row": 1, "col": 1
            },
            {
                "text": "✏️",
                "desc": "Modify Data",
                "command": self.open_modify,
                "row": 1, "col": 2
            },
            {
                "text": "👁️",
                "desc": "View Records",
                "command": self.view_all_records,
                "row": 2, "col": 0
            }
        ]
        
        # Configure grid weights
        for i in range(3):
            buttons_frame.grid_columnconfigure(i, weight=1)
        for i in range(3):
            buttons_frame.grid_rowconfigure(i, weight=1)
        
        # Create buttons
        for btn_info in buttons:
            btn_frame = Frame(buttons_frame, bg=self.WHITE, relief=tk.RAISED, bd=2)
            btn_frame.grid(row=btn_info["row"], column=btn_info["col"], sticky="nsew", padx=10, pady=10)
            
            # Button
            # icon-only button with slightly larger font for clarity
            btn = Button(btn_frame, text=btn_info["text"],
                        font=("Arial", 24), bg=self.PRIMARY_COLOR, fg=self.WHITE,
                        command=btn_info["command"],
                        activebackground=self.SECONDARY_COLOR, activeforeground=self.WHITE,
                        padx=20, pady=20, relief=tk.FLAT, cursor="hand2")
            btn.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            # Description label
            desc = Label(btn_frame, text=btn_info["desc"], 
                        font=("Arial", 9), bg=self.WHITE, fg=self.SECONDARY_COLOR)
            desc.pack(pady=(5, 10))
        
        # Footer frame
        footer_frame = Frame(self.root, bg=self.PRIMARY_COLOR, height=60)
        footer_frame.pack(fill=tk.X, padx=0, pady=0, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        footer_text = Label(footer_frame, text="Contact: 9389841227 | Email: info@cityhospital.com", 
                           font=("Arial", 10), bg=self.PRIMARY_COLOR, fg=self.WHITE)
        footer_text.pack(pady=15)
        
        exit_btn = Button(footer_frame, text="EXIT APPLICATION", 
                         font=("Arial", 10, "bold"), bg=self.ACCENT_COLOR, fg=self.WHITE,
                         command=self.root.destroy, relief=tk.FLAT, cursor="hand2")
        exit_btn.pack(side=tk.RIGHT, padx=20, pady=10)
    
    def create_form_window(self, title, width=500, height=600):
        """Create a professional form window"""
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry(f"{width}x{height}")
        window.resizable(False, False)
        window.configure(bg=self.LIGHT_COLOR)
        
        # Header
        header = Frame(window, bg=self.PRIMARY_COLOR, height=60)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        title_label = Label(header, text=title, font=("Arial", 18, "bold"), 
                           bg=self.PRIMARY_COLOR, fg=self.WHITE)
        title_label.pack(pady=15)
        
        # Content frame
        content = Frame(window, bg=self.LIGHT_COLOR)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        return window, content
    
    def open_registration(self):
        """Open registration form"""
        window, content = self.create_form_window("Patient Registration", 550, 550)
        # Instead of packing fields vertically, use a grid layout to keep
        # labels and entries aligned and avoid any resizing/distortion issues.
        field_defs = [
            ("Patient ID", "PATIENT_ID"),
            ("Full Name", "NAME"),
            ("Age", "AGE"),
            ("Gender (M/F)", "GENDER"),
            ("Phone Number", "PHONE"),
            ("Blood Group", "BG")
        ]

        entries = {}

        # create a frame to contain the grid so that padding can be applied
        form_frame = Frame(content, bg=self.LIGHT_COLOR)
        form_frame.pack(fill=tk.BOTH, expand=True)

        for row, (label_text, field_key) in enumerate(field_defs):
            label = Label(form_frame, text=label_text, font=("Arial", 11, "bold"),
                         bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR)
            label.grid(row=row, column=0, sticky='w', pady=8, padx=(0,10))

            entry = Entry(form_frame, font=("Arial", 11), width=35,
                         relief=tk.SOLID, bd=1, bg=self.WHITE, fg="#333333")
            entry.grid(row=row, column=1, sticky='ew', pady=8)
            entries[field_key] = entry

        # make second column expand when window resized
        form_frame.grid_columnconfigure(1, weight=1)
        
        def submit():
            try:
                if not all(entries[key].get() for key in entries):
                    messagebox.showwarning("Incomplete Form", "Please fill all fields", parent=window)
                    return
                
                values = tuple(entries[key].get() for key in ["PATIENT_ID", "NAME", "AGE", "GENDER", "PHONE", "BG"])
                
                self.cursor.execute(
                    "INSERT INTO patients (idno, name, age, gender, phone, bg) VALUES (?, ?, ?, ?, ?, ?)",
                    values
                )
                self.conn.commit()
                
                messagebox.showinfo("Success", "Patient registered successfully!", parent=window)
                window.destroy()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Patient ID already exists!", parent=window)
            except Exception as e:
                messagebox.showerror("Error", f"Registration failed: {e}", parent=window)
        
        # Submit button placed below the grid
        submit_btn = Button(content, text="REGISTER PATIENT", font=("Arial", 12, "bold"),
                   bg=self.PRIMARY_COLOR, fg=self.WHITE, command=submit,
                   activebackground=self.SECONDARY_COLOR, relief=tk.FLAT, cursor="hand2",
                   padx=20, pady=12)
        submit_btn.pack(pady=20, fill=tk.X)
    
    def open_appointment(self):
        """Open appointment booking"""
        window, content = self.create_form_window("Book Appointment", 500, 350)
        
        Label(content, text="Enter Your Patient ID:", font=("Arial", 11, "bold"), 
              bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR).pack(anchor='w', pady=(10, 5))
        
        id_entry = Entry(content, font=("Arial", 11), width=40, 
                        relief=tk.SOLID, bd=1, bg=self.WHITE)
        id_entry.pack(fill=tk.X, pady=(0, 20))
        
        def search():
            try:
                patient_id = id_entry.get().strip()
                if not patient_id:
                    messagebox.showwarning("Error", "Please enter Patient ID", parent=window)
                    return
                
                self.cursor.execute('SELECT * FROM patients WHERE idno = ?', (patient_id,))
                patient = self.cursor.fetchone()
                
                if not patient:
                    messagebox.showerror("Error", "Patient not found", parent=window)
                    return
                
                window.destroy()
                self.show_departments(patient)
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}", parent=window)
        
        search_btn = Button(content, text="SEARCH PATIENT", font=("Arial", 12, "bold"),
                           bg=self.PRIMARY_COLOR, fg=self.WHITE, command=search,
                           activebackground=self.SECONDARY_COLOR, relief=tk.FLAT, cursor="hand2",
                           padx=20, pady=12)
        search_btn.pack(pady=20, fill=tk.X)
    
    def show_departments(self, patient):
        """Show department selection"""
        window, content = self.create_form_window("Select Department", 550, 600)
        
        welcome_label = Label(content, text=f"Welcome, {patient[1].title()}", 
                             font=("Arial", 14, "bold"), bg=self.LIGHT_COLOR, fg=self.ACCENT_COLOR)
        welcome_label.pack(pady=(0, 20))
        
        dept_label = Label(content, text="Select Department:", font=("Arial", 11, "bold"),
                          bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR)
        dept_label.pack(anchor='w', pady=(10, 15))
        
        # Fetch departments from database
        self.cursor.execute("SELECT dept_id, name FROM departments ORDER BY dept_id")
        departments = self.cursor.fetchall()
        
        # Display departments
        for dept_id, dept_name in departments:
            dept_btn_text = f"{dept_id}. {dept_name}"
            dept_label_widget = Label(content, text=dept_btn_text, font=("Arial", 10),
                              bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR, justify=tk.LEFT)
            dept_label_widget.pack(anchor='w', pady=5)
        
        Label(content, text="Enter Department Number (1-6):", font=("Arial", 11, "bold"),
              bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR).pack(anchor='w', pady=(20, 5))
        
        dept_entry = Entry(content, font=("Arial", 11), width=20, 
                          relief=tk.SOLID, bd=1, bg=self.WHITE)
        dept_entry.pack(fill=tk.X, pady=(0, 20))
        
        def confirm():
            try:
                dept_num = int(dept_entry.get())
                
                # Verify department exists
                self.cursor.execute("SELECT dept_id, name FROM departments WHERE dept_id = ?", (dept_num,))
                dept = self.cursor.fetchone()
                
                if not dept:
                    messagebox.showwarning("Error", "Invalid department number", parent=window)
                    return
                
                # Get available doctors for this department
                self.cursor.execute("SELECT doc_id, name, room_no FROM doctors WHERE dept_id = ? ORDER BY RANDOM() LIMIT 1", (dept_num,))
                doctor_data = self.cursor.fetchone()
                
                if not doctor_data:
                    messagebox.showwarning("Error", "No doctors available in this department", parent=window)
                    return
                
                doc_id, doctor_name, room_no = doctor_data
                appointment_date = datetime.date.today() + datetime.timedelta(days=random.randint(1, 6))
                appointment_no = random.randint(10000, 99999)
                
                # Store appointment in database
                self.cursor.execute(
                    "INSERT INTO appointments (patient_id, doc_id, dept_id, appointment_date, appointment_no, status) VALUES (?, ?, ?, ?, ?, ?)",
                    (patient[0], doc_id, dept_num, appointment_date, appointment_no, 'Scheduled')
                )
                self.conn.commit()
                
                doctor = f"{doctor_name} ({room_no})"
                
                message = (f"Appointment Confirmed!\n\n"
                          f"Patient: {patient[1].title()}\n"
                          f"Department: {dept[1]}\n"
                          f"Doctor: {doctor}\n"
                          f"Date: {appointment_date}\n"
                          f"Appointment #: {appointment_no}\n\n"
                          f"Status: Scheduled")
                
                messagebox.showinfo("Appointment Confirmed", message, parent=window)
                window.destroy()
            except ValueError:
                messagebox.showwarning("Error", "Please enter a valid number", parent=window)
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}", parent=window)
        
        confirm_btn = Button(content, text="CONFIRM APPOINTMENT", font=("Arial", 12, "bold"),
                            bg=self.PRIMARY_COLOR, fg=self.WHITE, command=confirm,
                            activebackground=self.SECONDARY_COLOR, relief=tk.FLAT, cursor="hand2",
                            padx=20, pady=12)
        confirm_btn.pack(pady=20, fill=tk.X)
    
    def open_doctors(self):
        """Display doctors list from database"""
        window, content = self.create_form_window("Hospital Staff Directory", 700, 600)
        
        # Fetch doctors from database
        self.cursor.execute(
            "SELECT d.name, d.specialty, d.room_no FROM doctors d ORDER BY d.room_no"
        )
        doctors_data = self.cursor.fetchall()
        
        # Header row
        header_frame = Frame(content, bg=self.PRIMARY_COLOR)
        header_frame.pack(fill=tk.X, padx=0, pady=(0, 10))
        
        Label(header_frame, text="Doctor Name", font=("Arial", 11, "bold"), 
              bg=self.PRIMARY_COLOR, fg=self.WHITE, width=20, justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=10)
        Label(header_frame, text="Specialty", font=("Arial", 11, "bold"), 
              bg=self.PRIMARY_COLOR, fg=self.WHITE, width=25, justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=10)
        Label(header_frame, text="Room No", font=("Arial", 11, "bold"), 
              bg=self.PRIMARY_COLOR, fg=self.WHITE, width=10, justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=10)
        
        # Data rows
        for i, (doctor, specialty, room) in enumerate(doctors_data):
            row_frame = Frame(content, bg=self.WHITE if i % 2 == 0 else "#f9f9f9", relief=tk.SOLID, bd=1)
            row_frame.pack(fill=tk.X, padx=0, pady=2)
            
            Label(row_frame, text=doctor, font=("Arial", 10), width=20, 
                  bg=self.WHITE if i % 2 == 0 else "#f9f9f9", justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=8)
            Label(row_frame, text=specialty, font=("Arial", 10), width=25,
                  bg=self.WHITE if i % 2 == 0 else "#f9f9f9", justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=8)
            Label(row_frame, text=str(room), font=("Arial", 10), width=10,
                  bg=self.WHITE if i % 2 == 0 else "#f9f9f9", justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=8)
    
    def open_services(self):
        """Display available services from database"""
        window, content = self.create_form_window("Medical Services", 600, 500)
        
        # Fetch services from database
        self.cursor.execute("SELECT name, room_no FROM services ORDER BY room_no")
        services = self.cursor.fetchall()
        
        # Header
        header_frame = Frame(content, bg=self.PRIMARY_COLOR)
        header_frame.pack(fill=tk.X, padx=0, pady=(0, 10))
        
        Label(header_frame, text="Service Name", font=("Arial", 11, "bold"), 
              bg=self.PRIMARY_COLOR, fg=self.WHITE, width=40, justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=10)
        Label(header_frame, text="Room No", font=("Arial", 11, "bold"),
              bg=self.PRIMARY_COLOR, fg=self.WHITE, width=10, justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=10)
        
        # Services list
        for i, (service, room) in enumerate(services):
            row_frame = Frame(content, bg=self.WHITE if i % 2 == 0 else "#f9f9f9", relief=tk.SOLID, bd=1)
            row_frame.pack(fill=tk.X, padx=0, pady=2)
            
            Label(row_frame, text=service, font=("Arial", 10), width=40,
                  bg=self.WHITE if i % 2 == 0 else "#f9f9f9", justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=8)
            Label(row_frame, text=str(room), font=("Arial", 10), width=10,
                  bg=self.WHITE if i % 2 == 0 else "#f9f9f9", justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=8)
        
        # Contact info
        contact_frame = Frame(content, bg=self.ACCENT_COLOR)
        contact_frame.pack(fill=tk.X, pady=20)
        Label(contact_frame, text="📞 To book any service, call: 9389841227", 
              font=("Arial", 11, "bold"), bg=self.ACCENT_COLOR, fg=self.WHITE).pack(pady=10)
    
    def open_modify(self):
        """Open modify patient details"""
        window, content = self.create_form_window("Modify Patient Details", 500, 350)
        
        Label(content, text="Enter Patient ID:", font=("Arial", 11, "bold"),
              bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR).pack(anchor='w', pady=(10, 5))
        
        id_entry = Entry(content, font=("Arial", 11), width=40,
                        relief=tk.SOLID, bd=1, bg=self.WHITE)
        id_entry.pack(fill=tk.X, pady=(0, 20))
        
        def search():
            try:
                patient_id = id_entry.get().strip()
                if not patient_id:
                    messagebox.showwarning("Error", "Please enter Patient ID", parent=window)
                    return
                
                self.cursor.execute('SELECT * FROM patients WHERE idno = ?', (patient_id,))
                patient = self.cursor.fetchone()
                
                if not patient:
                    messagebox.showerror("Error", "Patient not found", parent=window)
                    return
                
                window.destroy()
                self.show_modify_form(patient_id, patient)
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}", parent=window)
        
        search_btn = Button(content, text="SEARCH PATIENT", font=("Arial", 12, "bold"),
                           bg=self.PRIMARY_COLOR, fg=self.WHITE, command=search,
                           activebackground=self.SECONDARY_COLOR, relief=tk.FLAT, cursor="hand2",
                           padx=20, pady=12)
        search_btn.pack(pady=20, fill=tk.X)
    
    def show_modify_form(self, patient_id, patient):
        """Show modification form with scrollable content"""
        window, content = self.create_form_window("Update Patient Information", 550, 650)

        # --- Scrollable canvas setup ---
        canvas = tk.Canvas(content, bg=self.LIGHT_COLOR, highlightthickness=0)
        scrollbar = tk.Scrollbar(content, orient="vertical", command=canvas.yview)
        scroll_frame = Frame(canvas, bg=self.LIGHT_COLOR)
        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- Content inside scroll_frame ---
        current_label = Label(scroll_frame, text="Current Details", font=("Arial", 12, "bold"),
                             bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR)
        current_label.pack(anchor='w', pady=(10, 15))

        current_data = [
            ("Name", patient[1]),
            ("Age", patient[2]),
            ("Gender", patient[3]),
            ("Phone", patient[4]),
            ("Blood Group", patient[5])
        ]

        for label_text, value in current_data:
            detail_frame = Frame(scroll_frame, bg=self.WHITE, relief=tk.SOLID, bd=1)
            detail_frame.pack(fill=tk.X, pady=3)
            Label(detail_frame, text=f"{label_text}:", font=("Arial", 10, "bold"),
                  bg=self.WHITE, fg=self.PRIMARY_COLOR, width=15, anchor='w').pack(side=tk.LEFT, padx=10, pady=8)
            Label(detail_frame, text=value, font=("Arial", 10),
                  bg=self.WHITE, fg="#333333").pack(side=tk.LEFT, padx=10, pady=8)

        new_label = Label(scroll_frame, text="Enter New Details (leave blank to keep current)",
                         font=("Arial", 11, "bold"), bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR)
        new_label.pack(anchor='w', pady=(20, 15))

        update_fields = [
            ("Name", patient[1]),
            ("Age", patient[2]),
            ("Gender", patient[3]),
            ("Phone", patient[4]),
            ("Blood Group", patient[5])
        ]

        update_frame = Frame(scroll_frame, bg=self.LIGHT_COLOR)
        update_frame.pack(fill=tk.BOTH, expand=True)

        fields = {}
        for row, (label_text, current_val) in enumerate(update_fields):
            label = Label(update_frame, text=label_text, font=("Arial", 10, "bold"),
                         bg=self.LIGHT_COLOR, fg=self.PRIMARY_COLOR)
            label.grid(row=row, column=0, sticky='w', pady=8, padx=(0,10))

            entry = Entry(update_frame, font=("Arial", 11), relief=tk.SOLID, bd=1, bg=self.WHITE)
            entry.grid(row=row, column=1, sticky='ew', pady=8)
            fields[label_text] = entry

        update_frame.grid_columnconfigure(1, weight=1)

        def update():
            try:
                new_name = fields["Name"].get() or patient[1]
                new_age = fields["Age"].get() or patient[2]
                new_gender = fields["Gender"].get() or patient[3]
                new_phone = fields["Phone"].get() or patient[4]
                new_bg = fields["Blood Group"].get() or patient[5]

                self.cursor.execute(
                    "UPDATE patients SET name=?, age=?, gender=?, phone=?, bg=? WHERE idno=?",
                    (new_name, new_age, new_gender, new_phone, new_bg, patient_id)
                )
                self.conn.commit()

                messagebox.showinfo("Success", "Patient details updated successfully!", parent=window)
                window.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Update failed: {e}", parent=window)

        update_btn = Button(scroll_frame, text="CONFIRM CHANGES", font=("Arial", 12, "bold"),
                   bg=self.PRIMARY_COLOR, fg=self.WHITE, command=update,
                   activebackground=self.SECONDARY_COLOR, relief=tk.FLAT, cursor="hand2",
                   padx=20, pady=12)
        update_btn.pack(pady=20, fill=tk.X)
    
    def view_all_records(self):
        """View all patient records with statistics"""
        window, content = self.create_form_window("All Patient Records", 850, 650)
        
        try:
            # Get statistics
            self.cursor.execute("SELECT COUNT(*) FROM patients")
            total_patients = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT COUNT(*) FROM appointments")
            total_appointments = self.cursor.fetchone()[0]
            
            # Display statistics
            stats_frame = Frame(content, bg=self.PRIMARY_COLOR)
            stats_frame.pack(fill=tk.X, padx=0, pady=(0, 15))
            
            Label(stats_frame, text=f"Total Patients: {total_patients}  |  Total Appointments: {total_appointments}", 
                  font=("Arial", 11, "bold"), bg=self.PRIMARY_COLOR, fg=self.WHITE).pack(pady=10)
            
            # Fetch patient records
            self.cursor.execute("SELECT * FROM patients ORDER BY registration_date DESC")
            records = self.cursor.fetchall()
            
            if not records:
                no_data_label = Label(content, text="No patient records found", 
                                     font=("Arial", 12), bg=self.LIGHT_COLOR, fg=self.ACCENT_COLOR)
                no_data_label.pack(pady=20)
                return
            
            # Header
            header_frame = Frame(content, bg=self.PRIMARY_COLOR)
            header_frame.pack(fill=tk.X, padx=0, pady=(0, 10))
            
            headers = [("Patient ID", 12), ("Name", 15), ("Age", 5), ("Gender", 6), ("Phone", 12), ("Blood Group", 8)]
            for header_text, width in headers:
                Label(header_frame, text=header_text, font=("Arial", 10, "bold"),
                      bg=self.PRIMARY_COLOR, fg=self.WHITE, width=width, anchor='w').pack(side=tk.LEFT, padx=5, pady=10)
            
            # Data rows
            for i, record in enumerate(records):
                row_frame = Frame(content, bg=self.WHITE if i % 2 == 0 else "#f9f9f9", relief=tk.SOLID, bd=1)
                row_frame.pack(fill=tk.X, padx=0, pady=2)
                
                widths = [12, 15, 5, 6, 12, 8]
                for j, (value, width) in enumerate(zip(record[:6], widths)):
                    Label(row_frame, text=str(value), font=("Arial", 9),
                          bg=self.WHITE if i % 2 == 0 else "#f9f9f9", width=width, anchor='w').pack(side=tk.LEFT, padx=5, pady=8)
        
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching records: {e}", parent=window)
    
    def view_appointments(self):
        """View all appointments"""
        window, content = self.create_form_window("Appointment Records", 950, 650)
        
        try:
            # Fetch appointments with related data
            self.cursor.execute("""
                SELECT a.appt_id, a.patient_id, p.name, d.name, dept.name, 
                       a.appointment_date, a.appointment_no, a.status
                FROM appointments a
                JOIN patients p ON a.patient_id = p.idno
                JOIN doctors d ON a.doc_id = d.doc_id
                JOIN departments dept ON a.dept_id = dept.dept_id
                ORDER BY a.appointment_date DESC
            """)
            appointments = self.cursor.fetchall()
            
            if not appointments:
                no_data_label = Label(content, text="No appointments found", 
                                     font=("Arial", 12), bg=self.LIGHT_COLOR, fg=self.ACCENT_COLOR)
                no_data_label.pack(pady=20)
                return
            
            # Header
            header_frame = Frame(content, bg=self.PRIMARY_COLOR)
            header_frame.pack(fill=tk.X, padx=0, pady=(0, 10))
            
            headers = [("Appt#", 7), ("Patient ID", 10), ("Patient Name", 12), 
                      ("Doctor", 12), ("Department", 12), ("Date", 10), ("Status", 10)]
            for header_text, width in headers:
                Label(header_frame, text=header_text, font=("Arial", 9, "bold"),
                      bg=self.PRIMARY_COLOR, fg=self.WHITE, width=width, anchor='w').pack(side=tk.LEFT, padx=3, pady=10)
            
            # Data rows
            for i, record in enumerate(appointments):
                row_frame = Frame(content, bg=self.WHITE if i % 2 == 0 else "#f9f9f9", relief=tk.SOLID, bd=1)
                row_frame.pack(fill=tk.X, padx=0, pady=2)
                
                widths = [7, 10, 12, 12, 12, 10, 10]
                display_values = [record[6], record[1], record[2], record[3], record[4], str(record[5]), record[7]]
                
                for value, width in zip(display_values, widths):
                    Label(row_frame, text=str(value), font=("Arial", 8),
                          bg=self.WHITE if i % 2 == 0 else "#f9f9f9", width=width, anchor='w').pack(side=tk.LEFT, padx=3, pady=8)
        
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching appointments: {e}", parent=window)
    
    def run(self):
        """Run the application"""
        self.root.mainloop()
        if self.conn:
            self.conn.close()


if __name__ == "__main__":
    app = HospitalApp()
    app.run()
