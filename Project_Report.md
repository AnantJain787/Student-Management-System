# PROJECT REPORT
## STUDENT MANAGEMENT SYSTEM USING PYTHON

### 1. Title
Student Management System Using Python

### 2. Abstract
The Student Management System is a desktop-based application developed using Python. It is designed to store and manage student information in a simple and organized way. The application uses Tkinter to provide a graphical user interface and SQLite to store records in a local database. It supports adding, viewing, searching, updating and deleting student records. The project demonstrates the practical use of Python programming, GUI development, database connectivity and CRUD operations.

### 3. Introduction
Managing student information manually can take time and make searching or updating records difficult. A computerized system can make these tasks more organized. This project provides a simple desktop application in which a user can enter student details and manage them through a graphical interface. The records are stored in an SQLite database and remain available when the application is closed and reopened.

### 4. Problem Statement
Manual handling of student records can lead to duplication, slow searching and difficulty in updating information. The project aims to provide a simple digital solution for storing and managing basic student details.

### 5. Objectives
1. To develop a desktop application using Python.
2. To create a simple and user-friendly GUI using Tkinter.
3. To store student information in an SQLite database.
4. To implement Create, Read, Update and Delete (CRUD) operations.
5. To provide search functionality using student name or roll number.
6. To validate user input and handle common errors.

### 6. Technologies Used
- Python: Main programming language and application logic.
- Tkinter: GUI components such as labels, entry fields, buttons and tables.
- SQLite: Local database for persistent storage.
- sqlite3: Python module used to communicate with SQLite.
- VS Code: Code editor used to write and run the program.

### 7. Hardware and Software Requirements
Software:
- Windows, macOS or Linux
- Python 3
- VS Code or another Python editor

Hardware:
- Computer or laptop
- Basic keyboard, mouse and display
- Recommended: 4 GB RAM or more

### 8. System Modules
1. Add Student: accepts student name, roll number, course and email and saves the record.
2. View Students: displays stored records in a table.
3. Search Student: filters records by name or roll number.
4. Update Student: edits the selected student's details.
5. Delete Student: removes the selected record after confirmation.
6. Clear Fields: resets the input form.

### 9. Database Design
Table name: students

| Field | Data type | Description |
|---|---|---|
| id | INTEGER | Primary key, automatically generated |
| name | TEXT | Student name |
| roll_no | TEXT | Unique roll number |
| course | TEXT | Course name |
| email | TEXT | Student email |

### 10. Working Methodology
1. The application starts and creates the database table if it does not already exist.
2. The Tkinter window displays the student form and records table.
3. The user enters student details.
4. The application validates that all fields are filled and checks the basic email format.
5. Python executes the relevant SQL query through sqlite3.
6. SQLite stores or retrieves the data.
7. The table refreshes to show the latest records.
8. The user can search, update or delete a selected record.

### 11. CRUD Operations
- Create: INSERT query adds a new student.
- Read: SELECT query displays student records.
- Update: UPDATE query modifies a selected record.
- Delete: DELETE query removes a selected record.

### 12. Testing
Suggested test cases:
1. Add a student with all valid details: record should be saved.
2. Leave a field empty: warning should appear.
3. Enter an existing roll number: duplicate warning should appear.
4. Search using a student's name: matching records should appear.
5. Select a record and update it: changed details should be saved.
6. Select a record and delete it: confirmation should appear before deletion.
7. Restart the application: previously saved records should still appear.

### 13. Advantages
- Easy to use graphical interface.
- Records are stored persistently in a local database.
- Faster searching and updating.
- Reduces repeated manual record handling.
- Demonstrates core Python and database concepts.

### 14. Limitations
- The current version is designed for local, single-computer use.
- It does not include login or role-based access.
- It stores basic student details only.
- Email validation is basic and does not verify whether an email account exists.

### 15. Future Scope
- Add login and administrator authentication.
- Add attendance and marks management.
- Export records to CSV or Excel.
- Add report generation.
- Move to a server-based database for multi-user access.

### 16. Conclusion
The Student Management System successfully demonstrates how Python, Tkinter and SQLite can be combined to create a useful desktop application. It supports basic student record management through CRUD operations and search functionality. The project provides practical experience in Python programming, GUI design, database connectivity, validation and testing.

### 17. References
1. Python Software Foundation, Python Documentation: https://docs.python.org/3/
2. Python Software Foundation, Tkinter Documentation: https://docs.python.org/3/library/tkinter.html
3. Python Software Foundation, sqlite3 Documentation: https://docs.python.org/3/library/sqlite3.html
4. SQLite Documentation: https://www.sqlite.org/docs.html
