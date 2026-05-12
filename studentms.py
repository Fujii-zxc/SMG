from tkinter import *


#LOG IN PAGE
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

Button(root, text="Login", width=15, bg="green", fg="white", command="").pack(pady=10)

Button(root, text="Register", width=15, bg="blue", fg="white", command="").pack(pady=10)

root.mainloop()