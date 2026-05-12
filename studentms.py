from tkinter import *
from tkinter import messagebox, ttk

#HOME PAGE

def open_home_win(username):

    root.withdraw()

    home_win = Toplevel(root)
    home_win.title("Home Page")
    home_win.geometry("800x650")
    home_win.resizable(False, False)

    Label(home_win, text="Student Information System",
      font=("Arial", 18, "bold")).pack(pady=10)

    Label(home_win, text =f"Welcome, {username}!",
          font=("Arial", 12)).pack(pady=10)
    
    form_frame = Frame(home_win)
    form_frame.pack(pady=10)

    Label(form_frame, text="Student ID").grid(row=0, column=0, padx=5, pady=5)

    entry_sid = Entry(form_frame)
    entry_sid.grid(row=0, column=1)

    Label(form_frame, text="Name").grid(row=1, column=0, padx=5, pady=5)

    entry_name = Entry(form_frame)
    entry_name.grid(row=1, column=1)

    Label(form_frame, text="Course").grid(row=2, column=0, padx=5, pady=5)

    coures_var = StringVar()
    combo_course = ttk.Combobox(form_frame, textvariable=coures_var, values=["BSIT", "BSCS", "BSCpE"],width=17, state="readonly")
    combo_course.grid(row=2, column=1)

    Label(form_frame, text="Year").grid(row=3, column=0, padx=5, pady=5)

    year_var = StringVar()
    combo_year = ttk.Combobox(form_frame, textvariable=year_var, values=["1st", "2nd", "3rd", "4th"],width=17, state="readonly")
    combo_year.grid(row=3, column=1)

    Label(form_frame, text="Gender").grid(row=4, column=0, padx=5, pady=5)

    gender_var = StringVar(value="none")
    Radiobutton(form_frame, text="Male", variable=gender_var, value="Male").grid(row=4, column=1, sticky="w")

    Radiobutton(form_frame, text="Female", variable=gender_var, value="Female").grid(row=4, column=2, sticky="w")

    scholar_var = IntVar()
    Checkbutton(form_frame, text="Scholar", variable=scholar_var).grid(row=5, column=1, sticky="w", pady=5)

    table_frame =Frame(home_win)
    table_frame.pack(pady=10)

    col_tup = ("Student ID", "Name", "Course", "Year","Gender", "Scholar")
    student_table = ttk.Treeview(table_frame, columns=col_tup, show="headings", height=8)
    
    for col in col_tup:
        student_table.heading(col, text=col, anchor="center")
        student_table.column(col, width=110, anchor="center")

    student_table.pack()

    button_frame = Frame(home_win)
    button_frame.pack(pady=5)

    def add_student():
        sid = entry_sid.get()
        name = entry_name.get()
        course = combo_course.get()
        year = combo_year.get()
        gender = gender_var.get()

        if scholar_var.get() == 1:
            scholar = "Yes"

        else:
            scholar = "No"

        if sid == "" or name == "" or course == "" or year =="":
            messagebox.showerror("Error", "All fields are required.")
            entry_sid.delete(0, END)
            entry_name.delete(0, END)
            combo_course.set("")
            combo_year.set("")
            gender_var.set("none")
            scholar_var.set(0)
            entry_sid.focus_set()
            return
        
        if gender == "none":
            messagebox.showerror("Error", "Please select gender.")
            return
        
        student_table.insert("", END, values=(sid, name, course, year, gender, scholar))
        messagebox.showinfo("Succes", "Student Added Successfully!")

        with open("students.txt"), "a" as file:
            file.write(f"{sid}, {name}, {course}, {year}, {gender}, {scholar}\n")

        entry_sid.delete(0, END)
        entry_name.delete(0, END)
        combo_course.set("")
        combo_year.set("")
        gender_var.set("none")
        scholar_var.set(0)
        entry_sid.focus_set()

    def clear_fields():
        entry_sid.delete(0, END)
        entry_name.delete(0, END)
        combo_course.set("")
        combo_year.set("")
        gender_var.set("none")
        scholar_var(0)
        entry_sid.focus_set()

    def insert_data():
        sid = entry_sid.get()
        name = entry_name.get()
        course = combo_course.get()
        year = combo_year.get()
        gender = gender_var.get()

        if scholar_var.get() == 1:
            scholar == "Yes"

        else: 
            scholar = "No"

        if sid == "" or name == "" or course == "" or year == "":
            messagebox.showerror("Error", "All frields are required.")
            clear_fields
            return
        
        if gender_var == "none":
            messagebox.showerror("Error", "please select gender")
            return
        
        with open("students.txt", "a") as file:
            file.write(f"{sid}, {name}, {course}, {year}, {gender}, {scholar}\n ")
        
        student_table.insert("", END, values=(sid, name, course, year, gender, scholar))
        messagebox.showerror("succes", "Student added succesfully")
        clear_fields
    
    Button(button_frame, text="Add Student", bg="green", fg="white", width=15, command=add_student).grid(row=0, column=0, padx=10)
    Button(button_frame, text="Delete Student", bg="blue", fg="white", width=15).grid(row=0, column=1, padx=10)

    def logout():
        confirm = messagebox.askyesno("Confirm Logout", "Are you sure want to logout?")

        if confirm:
            home_win.destroy()
            root.deiconify()
            entry_login_uname.delete(0, END)
            entry_login_pass.delete(0, END)
            entry_login_uname.focus_set()
            
    Button(home_win, text="Logout", bg="yellow", fg="white", width=12, 
           command=logout).pack(pady=20)
    
    home_win.protocol("WM_DELETE_WINDOW", logout)

    with open("students.txt", "r") as file:
        for line in file:
            sid, name, course, year, gender, scholar = line.strip().split(", ")
            student_table.insert("", END, values=(sid, name, course, year, gender, scholar))

#REGISTRATION WINDOW

def open_reg_win():
    reg_win = Toplevel(root)
    reg_win.title("Registration Page")
    reg_win.geometry("400x350")
    reg_win.resizable(False, False)
    reg_win.grab_set() # MAKE IT MODAL

    Label(reg_win, text="Registration Form",
    font=("Arial", 16, "bold")).pack(pady=10)
    
    Label(reg_win, text="Username").pack(pady=5)
    entry_reg_uname = Entry(reg_win, width=30)
    entry_reg_uname.pack()

    Label(reg_win, text="Email").pack(pady=5)
    entry_reg_email = Entry(reg_win, width=30)
    entry_reg_email.pack()

    Label(reg_win, text="Password").pack(pady=5)
    entry_reg_pass = Entry(reg_win, width=30, show= "*")
    entry_reg_pass.pack()

    Label(reg_win, text="Confirm Password").pack(pady=5)
    entry_reg_cpass = Entry(reg_win, width=30, show="*")
    entry_reg_cpass.pack()
    
    def register():
        uname = entry_reg_uname.get()
        email = entry_reg_email.get()
        password = entry_reg_pass.get()
        cpass = entry_reg_cpass.get()

        if uname == "" or email == "" or password == "" or cpass == "":
            messagebox.showerror("Error", "All fields are required.")
            entry_reg_uname.delete(0, END)
            entry_reg_email.delete(0, END)
            entry_reg_pass.delete(0, END)
            entry_reg_cpass.delete(0, END)
            entry_reg_uname.focus_set()
            return
        
        if password != cpass:
            messagebox.showerror("Error", "Passwords do not matched.")
            entry_reg_pass.delete(0, END)
            entry_reg_cpass.delete(0, END)
            entry_reg_pass.focus_set()
            return
        
        try:
            with open("user.txt", "r") as file:
                for line in file:
                    stored_uname, stored_email, stored_pass = line.strip().split(", ")
                    if uname == stored_uname:
                        messagebox.showerror("Error", "Email already exists.")
                        entry_reg_uname.delete(0, END)
                        entry_reg_email.delete(0, END)
                        entry_reg_pass.delete(0, END)
                        entry_reg_cpass.delete(0, END)
                        entry_reg_uname.focus_set()
                        return
                    
                    if email == stored_email:
                        messagebox.showerror("Error", "Email already exists.")
                        entry_reg_email.delete(0, END)
                        entry_reg_pass.delete(0, END)
                        entry_reg_cpass.delete(0, END)
                        entry_reg_email.focus_set()
                        return
        except FileNotFoundError:
            pass
        
        with open("users.txt", "a") as file:
            file.write(f"{uname}, {email}, {password}\n")
    
        messagebox.showinfo("Success", "Registration Successful")
        reg_win.destroy()
        
        
    Button(reg_win , text="Register", width=15, bg="blue",
            fg="white", command=register).pack(pady=20)

# LOG IN FUNCTION
def login():

    uname  = entry_login_uname.get()
    password = entry_login_pass.get()

    if uname == ""or password == "":
        messagebox.showerror("Error", "All fields are required.")
        return 
    
    try:
        with open("users.txt", "r") as file:
            for line in file:
                stored_uname, stored_email, stored_pass = line.strip().split(", ")
                if uname == stored_uname and password == stored_pass:
                    messagebox.showinfo("Success", "Login Succesful!")
                    open_home_win(uname)
                    return

        messagebox.showerror("Error", "Invalid Username or Password.")

    except FileNotFoundError:
        messagebox.showerror("Error", "No found.")

#LOG IN PAGE
root = Tk()
root.title("Login Page")
root.geometry("350x250")
root.resizable(False, False)

Label(root, text="Login Form",
      font=("Arial", 16, "bold")).pack(pady=10)

Label(root, text="Username").pack(pady=5)   
entry_login_uname = Entry(root, width=30)
entry_login_uname.pack()

Label(root, text="Password").pack(pady=5)   
entry_login_pass = Entry(root, width=30, show="*")
entry_login_pass.pack()

Button(root, text="Login", width=15, bg="green", fg="white", command=login).pack(pady=10)

Button(root, text="Register", width=15, bg="blue", fg="white", command=open_reg_win).pack(pady=10)

root.mainloop()