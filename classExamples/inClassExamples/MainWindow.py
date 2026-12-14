import tkinter as tk
import customtkinter as ctk
from dbConfig import create_conn
# import sys
# from pathlib import Path

# Create a connection to the database
conn = create_conn()
cursor = conn.cursor()

# Create a variable that defines application file paths.
# app_dir = Path(__file__).resolve().parent


# Build out the basic window

ctk.set_default_color_theme("dark-blue")
ctk.set_appearance_mode('dark')

window = ctk.CTk()
window.geometry("850x350")
window.title("My first UI")
# icon = tk.PhotoImage(file="inClassExamples/UCCS_Lion.png")
# window.iconbitmap()
# window.iconphoto(False, icon)

# Render the icon regardless of OS platform.
# if sys.platform == "win32":
#     window.iconbitmap(str(app_dir / "uccs.ico"))
# else:
#     icon = tk.PhotoImage(master=window, file=str(app_dir / "UCCS_Lion_Sm.png"))
#    window.iconphoto(False, icon)



# --------------BUTTON FUNCTIONS -----------------------

# Create display records function
def display_records():
    cursor.execute('select * from students')
    records = cursor.fetchall()
    msg = ""
    for record in records:
        msg += f"ID: {record[0]} | Name: {record[2]} {record[1]} | Email: {record[3]}\n"

    text_widget.delete('1.0', tk.END)
    text_widget.insert(tk.END, msg) # Inserts the new text in the textbox widget.

# Insert records
def insert_record():
    firstName = firstName_input.get()
    lastName = lastName_input.get()
    email = email_input.get()
    sql = "INSERT INTO students (firstName, lastName, email) VALUES (%s, %s, %s)"
    val = (firstName, lastName, email)
    cursor.execute(sql, (val))
    conn.commit()
    clear_inputs()

# Clear inputs
def clear_inputs():
    firstName_input.delete(0, tk.END)
    lastName_input.delete(0, tk.END)
    email_input.delete(0, tk.END)
    studentID_input.delete(0, tk.END)


# Search for records
def search_record():
    studentID = studentID_input.get()
    sql = 'SELECT * FROM STUDENTS WHERE studentID = %s'
    val = (studentID,)
    cursor.execute(sql, val)
    record = cursor.fetchone()
    if record:
        lastName_input.delete(0, tk.END)
        firstName_input.delete(0, tk.END)
        email_input.delete(0, tk.END)
        lastName_input.insert(0, record[1])
        firstName_input.insert(0, record[2])
        email_input.insert(0, record[3])


# Update record
def update_record():
    studentID = studentID_input.get()
    firstName = firstName_input.get()
    lastName = lastName_input.get()
    email = email_input.get()
    sql = 'UPDATE STUDENTS SET firstName = %s, lastName = %s, email = %s WHERE studentID = %s'
    val = (firstName, lastName, email, studentID)
    cursor.execute(sql, val)
    conn.commit()
    clear_inputs()


# Delete record
def delete_record():
    studentID_input.get()
    sql="DELETE FROM STUDENTS WHERE studentID=%s"
    val=(studentID_input.get(),)
    cursor.execute(sql, val)
    conn.commit()
    clear_inputs()




# ---------------BUTTONS ------------------------------
# -----------------------------------------------------

# ---------------RETRIEVE RECORDS ---------------------

# Create a button for displaying records
display_button = ctk.CTkButton(master=window, text="Display Records", command=display_records)
display_button.grid(
    row=0,
    rowspan=1,
    column=7,
    padx=5,
    pady=5,
    sticky='e'
)

# ------------------ INSERT RECORDS ------------------
insert_button = ctk.CTkButton(master=window, text="INSERT", command=insert_record)
insert_button.grid(
    row=5,
    column=0,
    padx=10,
    pady=5
)


# ------------------ SEARCH FOR RECORDS --------------
search_button = ctk.CTkButton(master=window, text="SEARCH", command=search_record)
search_button.grid(
    row = 4,
    column=0,
    padx=10,
    pady=5
)



# ------------------ UPDATE A RECORD ----------------
update_button=ctk.CTkButton(master=window, text="UPDATE", command=update_record)
update_button.grid(
    row = 4,
    column=1,
    padx=10,
    pady=5
)


# ------------------ DELETE A RECORD -----------------
delete_button=ctk.CTkButton(master=window, fg_color='red', hover_color='#ed13a4', text="DELETE", command=delete_record)
delete_button.grid(
    row = 5,
    column=1,
    padx=10,
    pady=5
)



# Create a text area for the records to be displayed.
text_widget = ctk.CTkTextbox(master=window, width=450)
text_widget.grid(row=1, rowspan=5, column=5, columnspan=3, padx=5, pady=5, sticky="e")


# --------- FAKE COLUMN TO ADD SOME SPACING ----------------
placeholder_label = ctk.CTkLabel(master=window, text="")
placeholder_label.grid(row=0, column=2, columnspan=4, padx=5, pady=5, sticky='e')


# ------------------ INPUT FIELDS AND LABELS ---------------

# STUDENT ID LABEL AND INPUT FIELDS
studentID_label = ctk.CTkLabel(master=window, text="Student ID: ")
studentID_label.grid(row=0, column=0, padx=25, pady=2, sticky='w')
studentID_input = ctk.CTkEntry(master=window)
studentID_input.grid(row=0, column=1, padx=2, pady=2, sticky='w')

# FIRST NAME LABEL AND INPUT
firstName_label = ctk.CTkLabel(master=window, text="First Name: ")
firstName_label.grid(row=1, column=0, padx=25, pady=2, sticky='w')
firstName_input = ctk.CTkEntry(master=window)
firstName_input.grid(row=1, column=1, padx=2, pady=2, sticky='w')

# LAST NAME LABEL AND INPUT
lastName_label = ctk.CTkLabel(master=window, text="Last Name: ")
lastName_label.grid(row=2, column=0, padx=25, pady=2, sticky='w')
lastName_input = ctk.CTkEntry(master=window)
lastName_input.grid(row=2, column=1, padx=2, pady=2, sticky='w')

# EMAIL LABEL AND INPUT
email_label = ctk.CTkLabel(master=window, text="Last Name: ")
email_label.grid(row=3, column=0, padx=25, pady=2, sticky='w')
email_input = ctk.CTkEntry(master=window)
email_input.grid(row=3, column=1, padx=2, pady=2, sticky='w')

# ------------------ INSERT RECORDS ------------------------



window.mainloop()