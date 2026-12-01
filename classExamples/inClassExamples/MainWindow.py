import tkinter as tk
import customtkinter as ctk
from dbConfig import create_conn

# Create a connection to the database
conn = create_conn()
cursor = conn.cursor()


# Build out the basic window

ctk.set_default_color_theme("dark-blue")
ctk.set_appearance_mode('dark')

window = ctk.CTk()
window.geometry("850x350")
window.title("My first UI")
window.iconbitmap(default="inClassExamples/uccs.ico")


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