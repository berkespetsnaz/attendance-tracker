import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime

class AttendanceTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Course Attendance Tracker")
        self.root.geometry("700x500")
        self.root.configure(bg='#f0f0f0')
        
        self.data_file = "attendance_data.json"
        self.courses = self.load_data()
        
        self.setup_ui()
        self.refresh_display()
    
    def load_data(self):
        """Load attendance data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_data(self):
        """Save attendance data to JSON file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.courses, f, indent=2)
            messagebox.showinfo("Success", "Data saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="📚 Course Attendance Tracker", 
            font=("Arial", 18, "bold"),
            bg='#f0f0f0',
            fg='#333'
        )
        title_label.pack(pady=15)
        
        # Frame for the treeview
        tree_frame = tk.Frame(self.root, bg='#f0f0f0')
        tree_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview for displaying courses
        columns = ("Course", "Absences", "Last Updated")
        self.tree = ttk.Treeview(
            tree_frame, 
            columns=columns, 
            show='headings',
            yscrollcommand=scrollbar.set,
            height=12
        )
        
        scrollbar.config(command=self.tree.yview)
        
        # Configure columns
        self.tree.heading("Course", text="Course Number")
        self.tree.heading("Absences", text="Absences")
        self.tree.heading("Last Updated", text="Last Updated")
        
        self.tree.column("Course", width=150, anchor=tk.CENTER)
        self.tree.column("Absences", width=150, anchor=tk.CENTER)
        self.tree.column("Last Updated", width=200, anchor=tk.CENTER)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=15)
        
        # Style for buttons
        button_style = {
            'font': ('Arial', 10, 'bold'),
            'width': 15,
            'height': 2
        }
        
        # Buttons
        btn_add_course = tk.Button(
            button_frame,
            text="➕ Add Course",
            bg='#4CAF50',
            fg='white',
            command=self.add_course,
            **button_style
        )
        btn_add_course.grid(row=0, column=0, padx=5)
        
        btn_mark_absent = tk.Button(
            button_frame,
            text="❌ Mark Absent",
            bg='#f44336',
            fg='white',
            command=self.mark_absent,
            **button_style
        )
        btn_mark_absent.grid(row=0, column=1, padx=5)
        
        btn_mark_present = tk.Button(
            button_frame,
            text="✓ Mark Present",
            bg='#2196F3',
            fg='white',
            command=self.mark_present,
            **button_style
        )
        btn_mark_present.grid(row=0, column=2, padx=5)
        
        btn_remove = tk.Button(
            button_frame,
            text="🗑 Remove Course",
            bg='#FF9800',
            fg='white',
            command=self.remove_course,
            **button_style
        )
        btn_remove.grid(row=1, column=0, padx=5, pady=5)
        
        btn_save = tk.Button(
            button_frame,
            text="💾 Save Data",
            bg='#9C27B0',
            fg='white',
            command=self.save_data,
            **button_style
        )
        btn_save.grid(row=1, column=1, padx=5, pady=5)
        
        btn_refresh = tk.Button(
            button_frame,
            text="🔄 Refresh",
            bg='#607D8B',
            fg='white',
            command=self.refresh_display,
            **button_style
        )
        btn_refresh.grid(row=1, column=2, padx=5, pady=5)
    
    def refresh_display(self):
        """Refresh the treeview display with current data"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add courses to treeview
        for course, data in sorted(self.courses.items()):
            absences = data.get('absences', 0)
            last_updated = data.get('last_updated', 'Never')
            
            self.tree.insert(
                '',
                tk.END,
                values=(course, absences, last_updated)
            )
    
    def add_course(self):
        """Add a new course"""
        course_num = simpledialog.askstring(
            "Add Course",
            "Enter course number:"
        )
        
        if course_num:
            course_num = course_num.strip()
            if course_num in self.courses:
                messagebox.showwarning("Warning", "Course already exists!")
                return
            
            absences = simpledialog.askinteger(
                "Add Course",
                f"Enter current absences for course {course_num}:",
                initialvalue=0
            )
            
            if absences is not None:
                self.courses[course_num] = {
                    'absences': absences,
                    'last_updated': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                self.refresh_display()
                messagebox.showinfo("Success", f"Course {course_num} added!")
    
    def mark_absent(self):
        """Mark student absent for selected course (increase absences)"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a course!")
            return
        
        item = self.tree.item(selected[0])
        course = str(item['values'][0])
        
        if course in self.courses:
            self.courses[course]['absences'] += 1
            self.courses[course]['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.refresh_display()
            messagebox.showinfo("Updated", f"Marked absent for course {course}\nTotal absences: {self.courses[course]['absences']}")
        else:
            messagebox.showerror("Error", f"Course {course} not found in data!")
    
    def mark_present(self):
        """Mark student present for selected course (decrease absences)"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a course!")
            return
        
        item = self.tree.item(selected[0])
        course = str(item['values'][0])
        
        if course in self.courses:
            if self.courses[course]['absences'] > 0:
                self.courses[course]['absences'] -= 1
                self.courses[course]['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.refresh_display()
                messagebox.showinfo("Updated", f"Corrected attendance for course {course}\nTotal absences: {self.courses[course]['absences']}")
            else:
                messagebox.showinfo("Info", "Absences already at 0!")
        else:
            messagebox.showerror("Error", f"Course {course} not found in data!")
    
    def remove_course(self):
        """Remove selected course"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a course!")
            return
        
        item = self.tree.item(selected[0])
        course = str(item['values'][0])
        
        if messagebox.askyesno("Confirm", f"Remove course {course}?"):
            if course in self.courses:
                del self.courses[course]
                self.refresh_display()
                messagebox.showinfo("Success", f"Course {course} removed!")
            else:
                messagebox.showerror("Error", f"Course {course} not found in data!")

def main():
    root = tk.Tk()
    app = AttendanceTracker(root)
    root.mainloop()

if __name__ == "__main__":
    main()
