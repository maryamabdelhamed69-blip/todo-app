from tkinter import *

window = Tk()
window.title("To Do List")
window.geometry("400x500")
window.config(bg="white")

tasks = []

# إضافة مهمة
def add_task():
    task = entry.get()

    if task != "":
        listbox.insert(END, task)
        entry.delete(0, END)

# حذف مهمة
def delete_task():
    selected = listbox.curselection()

    if selected:
        listbox.delete(selected)

# عنوان
title = Label(window,
              text="TO DO LIST",
              font=("Arial", 20, "bold"),
              bg="white")
title.pack(pady=10)

# مكان الكتابة
entry = Entry(window,
              font=("Arial", 14),
              width=25)
entry.pack(pady=10)

# زر الإضافة
add_button = Button(window,
                    text="Add Task",
                    font=("Arial", 12),
                    bg="lightblue",
                    command=add_task)
add_button.pack(pady=5)

# الليستة
listbox = Listbox(window,
                  width=30,
                  height=12,
                  font=("Arial", 14))
listbox.pack(pady=10)

# زر الحذف
delete_button = Button(window,
                       text="Delete Task",
                       font=("Arial", 12),
                       bg="pink",
                       command=delete_task)
delete_button.pack(pady=5)

window.mainloop()