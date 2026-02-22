import mysql.connector

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="abhi0253",
    database="student_db"
)

cur = db.cursor()

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Student
    if choice == "1":
        name = input("Enter name: ")
        marks = int(input("Enter marks: "))

        cur.execute("INSERT INTO students (name, marks) VALUES (%s, %s)", (name, marks))
        db.commit()

        print("Student added!")

    # View Students
    elif choice == "2":
        cur.execute("SELECT * FROM students")
        rows = cur.fetchall()

        print("\n--- Student List ---")
        for r in rows:
            print("ID:", r[0], "Name:", r[1], "Marks:", r[2])

    # Update Marks
    elif choice == "3":
        sid = int(input("Enter student ID: "))
        new_marks = int(input("Enter new marks: "))

        cur.execute("UPDATE students SET marks=%s WHERE id=%s", (new_marks, sid))
        db.commit()

        print("Marks updated!")

    # Delete Student
    elif choice == "4":
        sid = int(input("Enter student ID to delete: "))

        cur.execute("DELETE FROM students WHERE id=%s", (sid,))
        db.commit()

        print("Student deleted!")

    # Exit
    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
