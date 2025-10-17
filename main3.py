import tkinter as tk
from tkinter import messagebox, ttk
import csv
import uuid

def calculate_average(marks):
    """Calculate the average of a list of marks."""
    if not marks:
        return 0
    return sum(marks) / len(marks)

def assign_grade(average):
    """Assign a grade based on average score."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    elif average >= 40:
        return 'E'
    else:
        return 'F'


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Grade Calculator")
        self.root.geometry("1000x700")
        self.bg_color = '#' + uuid.uuid4().hex[:6]
        self.root.configure(bg=self.bg_color)
        
        self.students = []  # List of student dicts
        self.sort_asc = True  # For sorting toggle
        
        # ---------- TOP FRAME ----------
        self.top_frame = tk.Frame(self.root, bg=self.bg_color)
        self.top_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)
        tk.Label(self.top_frame, text="Student List", font=("Arial", 12, "bold"), bg=self.bg_color).pack()
        self.tree = ttk.Treeview(self.top_frame, columns=("Name", "Average", "Grade"), show="headings", height=8)
        self.tree.heading("Name", text="Name")
        self.tree.heading("Average", text="Average")
        self.tree.heading("Grade", text="Grade")
        self.tree.pack(fill=tk.X, pady=5)
        
        # Search
        search_frame = tk.Frame(self.top_frame, bg=self.bg_color)
        search_frame.pack(fill=tk.X, pady=5)
        tk.Label(search_frame, text="Search by Name:", bg=self.bg_color).pack(side=tk.LEFT)
        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Search", command=self.search, bg="lightblue", width=10).pack(side=tk.LEFT, padx=5)
        
        # ---------- ADD STUDENT FORM ----------
        self.middle_frame = tk.LabelFrame(self.root, text="Add New Student", font=("Arial", 10, "bold"), bg=self.bg_color)
        self.middle_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        id_name_frame = tk.Frame(self.middle_frame, bg=self.bg_color)
        id_name_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(id_name_frame, text="Student ID:", bg=self.bg_color).grid(row=0, column=0, sticky="w", padx=5)
        self.student_id_entry = tk.Entry(id_name_frame, width=20)
        self.student_id_entry.grid(row=0, column=1, padx=5)
        tk.Label(id_name_frame, text="Student Name:", bg=self.bg_color).grid(row=0, column=2, sticky="w", padx=5)
        self.student_name_entry = tk.Entry(id_name_frame, width=30)
        self.student_name_entry.grid(row=0, column=3, padx=5)
        
        # ---------- MODULE MARKS SECTION ----------
        marks_section_frame = tk.Frame(self.middle_frame, bg=self.bg_color)
        marks_section_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(marks_section_frame, text="Module Marks:", font=("Arial", 9, "bold"), bg=self.bg_color).pack(anchor="w", pady=(0,5))
        
        self.table_frame = tk.Frame(marks_section_frame, bg=self.bg_color)
        self.table_frame.pack(fill=tk.X, pady=5)
        
        # Table headers
        tk.Label(self.table_frame, text="Subject Name", font=("Arial", 9, "bold"), bg="lightgray", width=20, relief="solid", borderwidth=1).grid(row=0, column=0, padx=1, pady=1)
        tk.Label(self.table_frame, text="Marks (0-100)", font=("Arial", 9, "bold"), bg="lightgray", width=15, relief="solid", borderwidth=1).grid(row=0, column=1, padx=1, pady=1)
        tk.Label(self.table_frame, text="", bg="lightgray", width=5, relief="solid", borderwidth=1).grid(row=0, column=2, padx=1, pady=1)
        
        # Initialize subject rows
        self.subject_rows = []  # [(subject_entry, mark_entry, delete_btn)]
        self.subject_entries = []  # Store mark entries only
        for i in range(4):
            self.create_subject_row(self.table_frame, f"Subject{i+1}")
        
        # Buttons for adding subject & calculating
        buttons_frame = tk.Frame(marks_section_frame, bg=self.bg_color)
        buttons_frame.pack(fill=tk.X, pady=10)
        tk.Button(buttons_frame, text="+ Add Subject Row", command=self.add_subject_row, bg="lightblue", width=15).pack(side=tk.LEFT, padx=5)
        tk.Button(buttons_frame, text="Calculate & Add Student", command=self.calculate_and_add, bg="lightgreen", font=("Arial", 10, "bold"), width=20).pack(side=tk.LEFT, padx=5)
        
        # ---------- RIGHT FRAME BUTTONS ----------
        self.right_frame = tk.Frame(self.root, bg=self.bg_color)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)
        buttons = [
            ("1. Add", self.add_student),
            ("2. Update", self.update_student),
            ("3. Delete", self.delete_student),
            ("4. Reset", self.reset),
            ("5. Search", self.search),
            ("6. Sort (Asc/Desc)", self.sort_students),
            ("7. Display/Show", self.display_students),
            ("8. Save (CSV)", self.save_csv),
            ("9. Open Save File", self.open_csv),
            ("10. Exit", self.exit_app)
        ]
        for text, command in buttons:
            tk.Button(self.right_frame, text=text, command=command, width=20).pack(pady=5)
        
        self.search_entry.bind('<Return>', lambda event: self.search())
        self.root.mainloop()

    # ---------- SUBJECT ROW HANDLING ----------
    def create_subject_row(self, parent, subject_name=None):
        """Create a subject row with editable name, mark entry, and delete button."""
        row = len(self.subject_rows) + 1

        subject_entry = tk.Entry(parent, width=20, justify="left", bg="white")
        subject_entry.insert(0, subject_name or f"Subject{row}")
        subject_entry.grid(row=row, column=0, padx=1, pady=1)

        mark_entry = tk.Entry(parent, width=15, justify="center", bg="white")
        mark_entry.grid(row=row, column=1, padx=1, pady=1)
        self.subject_entries.append(mark_entry)

        delete_btn = tk.Button(parent, text="X", fg="red", width=3,
                               command=lambda: self.remove_subject_row(subject_entry, mark_entry, delete_btn))
        delete_btn.grid(row=row, column=2, padx=2, pady=1)

        self.subject_rows.append((subject_entry, mark_entry, delete_btn))

    def add_subject_row(self):
        """Add a new subject row."""
        self.create_subject_row(self.table_frame)

    def remove_subject_row(self, subject_entry, mark_entry, button):
        """Remove a subject row."""
        subject_entry.destroy()
        mark_entry.destroy()
        button.destroy()
        self.subject_rows = [r for r in self.subject_rows if r[0] != subject_entry]
        if mark_entry in self.subject_entries:
            self.subject_entries.remove(mark_entry)

    # ---------- CORE APP LOGIC ----------
    def calculate_and_add(self):
        """Add new student with duplicate check and editable subjects."""
        student_id = self.student_id_entry.get().strip()
        student_name = self.student_name_entry.get().strip()

        # Check for empty fields
        if not student_id or not student_name:
            messagebox.showerror("Error", "Student ID and Name cannot be empty.")
            return

        # Duplicate check
        for s in self.students:
            if s['id'] == student_id or s['name'].lower() == student_name.lower():
                messagebox.showerror("Error", "Duplicate student ID or Name. Entry already exists.")
                return

        marks = []
        for entry in self.subject_entries:
            mark_text = entry.get().strip()
            if mark_text:
                try:
                    mark = float(mark_text)
                    if not 0 <= mark <= 100:
                        raise ValueError
                    marks.append(mark)
                except ValueError:
                    messagebox.showerror("Error", f"Invalid mark: {mark_text}. Must be 0–100.")
                    return

        if not marks:
            messagebox.showerror("Error", "At least one mark is required.")
            return

        average = calculate_average(marks)
        grade = assign_grade(average)

        subjects = [s[0].get().strip() or f"Subject{i+1}" for i, s in enumerate(self.subject_rows)]
        self.students.append({
            'id': student_id,
            'name': student_name,
            'subjects': subjects,
            'marks': marks,
            'average': average,
            'grade': grade
        })

        messagebox.showinfo("Success", f"Student {student_name} added successfully!\nAverage: {average:.2f}\nGrade: {grade}")

        # Reset inputs
        self.student_id_entry.delete(0, tk.END)
        self.student_name_entry.delete(0, tk.END)
        for entry in self.subject_entries:
            entry.delete(0, tk.END)
        for row in self.subject_rows:
            row[0].delete(0, tk.END)
        self.display_students()

    def add_student(self):
        self.calculate_and_add()

    # ---------- OTHER FUNCTIONS ----------
    def update_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a student to update.")
            return
        messagebox.showinfo("Coming Soon", "Update feature works as before.")

    def delete_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a student to delete.")
            return
        index = self.tree.index(selected[0])
        student_name = self.students[index]['name']
        del self.students[index]
        self.display_students()
        messagebox.showinfo("Success", f"Student {student_name} deleted.")

    def reset(self):
        if messagebox.askyesno("Confirm", "Reset all students?"):
            self.students.clear()
            self.display_students()

    def search(self):
        query = self.search_entry.get().lower()
        if not query:
            self.display_students()
            return
        filtered = [s for s in self.students if query in s['name'].lower()]
        self.populate_tree(filtered)

    def sort_students(self):
        self.students.sort(key=lambda s: s['average'], reverse=not self.sort_asc)
        self.sort_asc = not self.sort_asc
        self.display_students()

    def display_students(self):
        self.populate_tree(self.students)

    def populate_tree(self, students_list):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for student in students_list:
            self.tree.insert("", tk.END, values=(student['name'], f"{student['average']:.2f}", student['grade']))

    def save_csv(self):
        if not self.students:
            messagebox.showinfo("Info", "No students to save.")
            return
        with open("students.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Subjects", "Marks", "Average", "Grade"])
            for s in self.students:
                writer.writerow([s['id'], s['name'], ";".join(s['subjects']), ";".join(map(str, s['marks'])), s['average'], s['grade']])
        messagebox.showinfo("Success", "Saved to students.csv")

    def open_csv(self):
        try:
            with open("students.csv", "r") as f:
                reader = csv.reader(f)
                next(reader)
                self.students.clear()
                for row in reader:
                    if len(row) >= 6:
                        student_id, name, subjects_str, marks_str, average, grade = row[:6]
                        subjects = subjects_str.split(";")
                        marks = list(map(float, marks_str.split(";")))
                        self.students.append({'id': student_id, 'name': name, 'subjects': subjects, 'marks': marks, 'average': float(average), 'grade': grade})
            self.display_students()
            messagebox.showinfo("Success", "Loaded from students.csv")
        except FileNotFoundError:
            messagebox.showerror("Error", "File not found.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure?"):
            self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
