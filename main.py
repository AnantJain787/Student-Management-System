import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

DB_NAME = "students.db"


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1050x650")
        self.root.minsize(900, 560)
        self.root.configure(bg="#f2f5f9")

        self.selected_student_id = None

        self.create_database()
        self.create_styles()
        self.create_widgets()
        self.load_students()

    def create_database(self):
        """Create the database and students table if they do not exist."""
        with sqlite3.connect(DB_NAME) as connection:
            cursor = connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    roll_no TEXT NOT NULL UNIQUE,
                    course TEXT NOT NULL,
                    email TEXT NOT NULL
                )
            """)
            connection.commit()

    def create_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="white",
            foreground="#263238",
            rowheight=29,
            fieldbackground="white",
            font=("Arial", 10)
        )
        style.configure(
            "Treeview.Heading",
            background="#243b55",
            foreground="white",
            font=("Arial", 10, "bold")
        )
        style.map("Treeview", background=[("selected", "#b8d8f5")])

    def create_widgets(self):
        heading = tk.Label(
            self.root,
            text="STUDENT MANAGEMENT SYSTEM",
            font=("Arial", 22, "bold"),
            bg="#243b55",
            fg="white",
            pady=17
        )
        heading.pack(fill="x")

        main_frame = tk.Frame(self.root, bg="#f2f5f9", padx=18, pady=15)
        main_frame.pack(fill="both", expand=True)

        form_frame = tk.LabelFrame(
            main_frame,
            text=" Student Details ",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#243b55",
            padx=15,
            pady=12
        )
        form_frame.pack(fill="x", pady=(0, 12))

        self.name_var = tk.StringVar()
        self.roll_var = tk.StringVar()
        self.course_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.search_var = tk.StringVar()

        fields = [
            ("Student Name", self.name_var),
            ("Roll Number", self.roll_var),
            ("Course", self.course_var),
            ("Email", self.email_var)
        ]

        for index, (label_text, variable) in enumerate(fields):
            row = index // 2
            col = (index % 2) * 2
            tk.Label(
                form_frame, text=label_text, bg="white",
                font=("Arial", 10, "bold")
            ).grid(row=row, column=col, sticky="w", padx=8, pady=9)

            entry = ttk.Entry(form_frame, textvariable=variable, width=35)
            entry.grid(row=row, column=col + 1, sticky="ew", padx=8, pady=9)

        form_frame.columnconfigure(1, weight=1)
        form_frame.columnconfigure(3, weight=1)

        button_frame = tk.Frame(main_frame, bg="#f2f5f9")
        button_frame.pack(fill="x", pady=(0, 12))

        self.make_button(button_frame, "Add Student", self.add_student, "#287a46").pack(side="left", padx=4)
        self.make_button(button_frame, "Update Student", self.update_student, "#2369a8").pack(side="left", padx=4)
        self.make_button(button_frame, "Delete Student", self.delete_student, "#b83b3b").pack(side="left", padx=4)
        self.make_button(button_frame, "Clear Fields", self.clear_fields, "#626b73").pack(side="left", padx=4)

        search_frame = tk.Frame(main_frame, bg="#f2f5f9")
        search_frame.pack(fill="x", pady=(0, 10))

        tk.Label(
            search_frame, text="Search by name or roll number:",
            bg="#f2f5f9", font=("Arial", 10, "bold")
        ).pack(side="left", padx=(2, 8))

        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=32)
        search_entry.pack(side="left", padx=4)
        search_entry.bind("<KeyRelease>", self.search_students)

        self.make_button(search_frame, "Show All", self.show_all_students, "#243b55").pack(side="left", padx=8)

        table_frame = tk.Frame(main_frame, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "roll_no", "course", "email")
        self.student_table = ttk.Treeview(
            table_frame, columns=columns, show="headings", selectmode="browse"
        )

        headings = {
            "id": "ID",
            "name": "Student Name",
            "roll_no": "Roll Number",
            "course": "Course",
            "email": "Email"
        }
        widths = {"id": 55, "name": 210, "roll_no": 130, "course": 170, "email": 250}

        for column in columns:
            self.student_table.heading(column, text=headings[column])
            self.student_table.column(column, width=widths[column], anchor="center")

        vertical_scroll = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.student_table.yview
        )
        self.student_table.configure(yscrollcommand=vertical_scroll.set)
        self.student_table.pack(side="left", fill="both", expand=True)
        vertical_scroll.pack(side="right", fill="y")
        self.student_table.bind("<<TreeviewSelect>>", self.select_student)

        footer = tk.Label(
            main_frame,
            text="Python • Tkinter • SQLite",
            bg="#f2f5f9",
            fg="#59636e",
            font=("Arial", 9)
        )
        footer.pack(anchor="e", pady=(8, 0))

    def make_button(self, parent, text, command, color):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            padx=13,
            pady=8,
            font=("Arial", 9, "bold"),
            cursor="hand2"
        )

    def validate_fields(self):
        name = self.name_var.get().strip()
        roll_no = self.roll_var.get().strip()
        course = self.course_var.get().strip()
        email = self.email_var.get().strip()

        if not all([name, roll_no, course, email]):
            messagebox.showwarning("Missing Information", "Please fill in all four fields.")
            return None

        if "@" not in email or "." not in email.split("@")[-1]:
            messagebox.showwarning("Invalid Email", "Please enter a valid email address.")
            return None

        return name, roll_no, course, email

    def add_student(self):
        details = self.validate_fields()
        if details is None:
            return

        try:
            with sqlite3.connect(DB_NAME) as connection:
                cursor = connection.cursor()
                cursor.execute(
                    "INSERT INTO students (name, roll_no, course, email) VALUES (?, ?, ?, ?)",
                    details
                )
                connection.commit()

            messagebox.showinfo("Success", "Student record added successfully.")
            self.clear_fields()
            self.load_students()

        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Roll Number", "This roll number already exists.")
        except sqlite3.Error as error:
            messagebox.showerror("Database Error", str(error))

    def load_students(self, records=None):
        for item in self.student_table.get_children():
            self.student_table.delete(item)

        if records is None:
            with sqlite3.connect(DB_NAME) as connection:
                cursor = connection.cursor()
                cursor.execute(
                    "SELECT id, name, roll_no, course, email FROM students ORDER BY id DESC"
                )
                records = cursor.fetchall()

        for record in records:
            self.student_table.insert("", "end", values=record)

    def search_students(self, event=None):
        search_text = self.search_var.get().strip()

        with sqlite3.connect(DB_NAME) as connection:
            cursor = connection.cursor()
            cursor.execute(
                """SELECT id, name, roll_no, course, email
                   FROM students
                   WHERE name LIKE ? OR roll_no LIKE ?
                   ORDER BY id DESC""",
                (f"%{search_text}%", f"%{search_text}%")
            )
            records = cursor.fetchall()

        self.load_students(records)

    def show_all_students(self):
        self.search_var.set("")
        self.load_students()

    def select_student(self, event=None):
        selected_items = self.student_table.selection()
        if not selected_items:
            return

        values = self.student_table.item(selected_items[0], "values")
        self.selected_student_id = values[0]

        self.name_var.set(values[1])
        self.roll_var.set(values[2])
        self.course_var.set(values[3])
        self.email_var.set(values[4])

    def update_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning("Select Student", "Please select a student record from the table.")
            return

        details = self.validate_fields()
        if details is None:
            return

        try:
            with sqlite3.connect(DB_NAME) as connection:
                cursor = connection.cursor()
                cursor.execute(
                    """UPDATE students
                       SET name = ?, roll_no = ?, course = ?, email = ?
                       WHERE id = ?""",
                    (*details, self.selected_student_id)
                )
                connection.commit()

            messagebox.showinfo("Success", "Student record updated successfully.")
            self.clear_fields()
            self.load_students()

        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate Roll Number", "Another student already uses this roll number.")
        except sqlite3.Error as error:
            messagebox.showerror("Database Error", str(error))

    def delete_student(self):
        if self.selected_student_id is None:
            messagebox.showwarning("Select Student", "Please select a student record from the table.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this student record?"
        )
        if not confirm:
            return

        try:
            with sqlite3.connect(DB_NAME) as connection:
                cursor = connection.cursor()
                cursor.execute(
                    "DELETE FROM students WHERE id = ?",
                    (self.selected_student_id,)
                )
                connection.commit()

            messagebox.showinfo("Deleted", "Student record deleted successfully.")
            self.clear_fields()
            self.load_students()

        except sqlite3.Error as error:
            messagebox.showerror("Database Error", str(error))

    def clear_fields(self):
        self.name_var.set("")
        self.roll_var.set("")
        self.course_var.set("")
        self.email_var.set("")
        self.selected_student_id = None
        self.student_table.selection_remove(self.student_table.selection())


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()
