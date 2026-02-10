import tkinter as tk
from tkinter import messagebox, ttk
# This imports your existing database connection from app.py
from app import db, cur

class EmployeeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management System - Desktop")
        self.root.geometry("700x550")

        # --- Input Section ---
        input_frame = tk.LabelFrame(root, text="Add New Employee", padx=10, pady=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(input_frame, text="Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = tk.Entry(input_frame, width=30)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Email:").grid(row=1, column=0, sticky="w")
        self.email_entry = tk.Entry(input_frame, width=30)
        self.email_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Salary:").grid(row=2, column=0, sticky="w")
        self.salary_entry = tk.Entry(input_frame, width=30)
        self.salary_entry.grid(row=2, column=1, padx=5, pady=5)

        # Submit Button
        self.submit_btn = tk.Button(input_frame, text="Add Employee", bg="#4CAF50", fg="white", command=self.add_emp)
        self.submit_btn.grid(row=3, column=1, pady=10, sticky="e")

        # --- Table Section ---
        table_frame = tk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Scrollbar for the table
        scrolly = tk.Scrollbar(table_frame, orient="vertical")
        
        self.tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Email", "Salary"), show='headings', yscrollcommand=scrolly.set)
        scrolly.config(command=self.tree.yview)
        scrolly.pack(side="right", fill="y")

        for col in ("ID", "Name", "Email", "Salary"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        
        self.tree.pack(side="left", fill="both", expand=True)

        # --- Control Buttons ---
        btn_frame = tk.Frame(root, pady=15)
        btn_frame.pack()

        tk.Button(btn_frame, text="Refresh List", width=15, command=self.load_data).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Remove Selected", width=15, bg="#f44336", fg="white", command=self.delete_emp).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Promote (10%)", width=15, bg="#2196F3", fg="white", command=self.promote_emp).grid(row=0, column=2, padx=5)

        # Initial data load
        self.load_data()

    def add_emp(self):
        name = self.name_entry.get()
        email = self.email_entry.get()
        salary = self.salary_entry.get()

        if not (name and email and salary):
            messagebox.showwarning("Input Error", "Please fill in all cells!")
            return
        
        try:
            # SQL Logic
            cur.execute("INSERT INTO users_info (name, email, salary) VALUES (%s, %s, %s)", (name, email, salary))
            db.commit()

            # --- EMPTY THE CELLS AFTER ADDING ---
            self.name_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
            self.salary_entry.delete(0, tk.END)

            messagebox.showinfo("Success", f"Employee {name} added successfully!")
            self.load_data()
            
        except Exception as e:
            messagebox.showerror("Database Error", f"Could not save data: {e}")

    def load_data(self):
        """Fetches data from MySQL and updates the table"""
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        cur.execute("SELECT * FROM users_info")
        rows = cur.fetchall()
        for row in rows:
            self.tree.insert("", "end", values=(row['id'], row['name'], row['email'], row['salary']))

    def delete_emp(self):
        """Deletes the row selected in the table"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection", "Select an employee from the list first!")
            return
        
        # Get ID from the first column of the selected row
        emp_id = self.tree.item(selected)['values'][0]
        
        if messagebox.askyesno("Confirm", "Are you sure you want to remove this employee?"):
            cur.execute('DELETE FROM users_info WHERE id=%s', (emp_id,))
            db.commit()
            self.load_data()

    def promote_emp(self):
        """Updates salary for the selected row"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection", "Select an employee to promote!")
            return
        
        emp_id = self.tree.item(selected)['values'][0]
        cur.execute('UPDATE users_info SET salary = salary * 1.10 WHERE id=%s', (emp_id,))
        db.commit()
        self.load_data()
        messagebox.showinfo("Promoted", "Salary increased by 10%!")

if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeGUI(root)
    root.mainloop()
