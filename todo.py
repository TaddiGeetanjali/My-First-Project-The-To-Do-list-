
import sqlite3

# Connect to database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create study tasks table
cursor.execute("""
CREATE TABLE IF NOT EXISTS study_tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    task TEXT NOT NULL,
    deadline TEXT,
    priority TEXT,
    status TEXT DEFAULT 'Pending'
)
""")

conn.commit()


# Add a study task
def add_task():
    subject = input("Enter subject: ").strip()
    task = input("Enter study task: ").strip()
    deadline = input("Enter deadline (YYYY-MM-DD): ").strip()
    priority = input("Priority (High/Medium/Low): ").strip().capitalize()

    if not subject or not task:
        print("Subject and task cannot be empty!")
        return

    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority!")
        return

    cursor.execute("""
    INSERT INTO study_tasks
    (subject, task, deadline, priority)
    VALUES (?, ?, ?, ?)
    """, (subject, task, deadline, priority))

    conn.commit()
    print("Study task added successfully!")


# View all tasks
def view_tasks():
    cursor.execute("SELECT * FROM study_tasks")
    tasks = cursor.fetchall()

    if not tasks:
        print("No study tasks available!")
        return

    for item in tasks:
        print(
            item[0], "-", item[1], "-", item[2],
            "-", item[3], "-", item[4], "-", item[5]
        )


# Complete a task
def complete_task():
    try:
        task_id = int(input("Enter task ID: "))

        cursor.execute("""
        UPDATE study_tasks
        SET status = 'Completed'
        WHERE id = ?
        """, (task_id,))

        conn.commit()

        if cursor.rowcount > 0:
            print("Task completed successfully!")
        else:
            print("Task ID not found!")

    except ValueError:
        print("Enter a valid task ID!")


# Show study progress
def show_progress():
    cursor.execute("SELECT COUNT(*) FROM study_tasks")
    total = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*) FROM study_tasks
    WHERE status = 'Completed'
    """)
    completed = cursor.fetchone()[0]

    pending = total - completed

    print("\n===== STUDY PROGRESS =====")
    print("Total Tasks:", total)
    print("Completed:", completed)
    print("Pending:", pending)

    if total > 0:
        percentage = (completed / total) * 100
        print("Progress:", round(percentage, 2), "%")
    else:
        print("Progress: 0%")


# Main menu
while True:
    print("\n===== SMART STUDENT STUDY PLANNER =====")
    print("1. Add Study Task")
    print("2. View All Tasks")
    print("3. Complete Task")
    print("4. Show Study Progress")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        show_progress()
    elif choice == "5":
        print("Thank you for using Study Planner!")
        break
    else:
        print("Invalid choice!")

conn.close()
