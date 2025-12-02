from tkinter import *

def start_quiz(root):
    root.withdraw()  # Hide main menu
    from quiz import Quiz
    app = Quiz(root)  # Start quiz
    root.deiconify()
    
def start_alarm(root):
    root.withdraw()
    from simple_alarm import Alarm
    app = Alarm()
    root.deiconify()

def start_ToDoList(root):
    root.withdraw()
    from ToDoList import To_Do_List
    app = To_Do_List()
    root.deiconify()

def main_menu(root):
    for widget in root.winfo_children():
        widget.destroy()
    root.title("Main Menu")
    root.geometry("400x300")
    root.configure(bg="lightblue")
    label_main = Label(root, text="Choose Your Application", font=("Comic Sans Ms", 20, "bold"), bg="lightblue")
    label_main.pack(pady=30)

    button_quiz = Button(root, text="Quiz App", font=("Comic Sans Ms", 12), bg="Blanched Almond", width=20, command=lambda: start_quiz(root))
    button_quiz.pack(pady=10)
    button_alarm = Button(root, text="Alarm Clock", font=("Comic Sans Ms", 12), bg="Blanched Almond", width=20, command=lambda: start_alarm(root))
    button_alarm.pack(pady=10)
    button_ToDoList = Button(root, text="To-Do-List", font=("Comic Sans Ms",12), bg="Blanched Almond", width=20, command=lambda: start_ToDoList(root))
    button_ToDoList.pack(pady=10)
    button_exit = Button(root, text="Exit", font=("Comic Sans Ms", 12), bg="salmon", width=20, command=root.quit)
    button_exit.pack(pady=10)
    # Main Application
    
if __name__ == "__main__":
    root = Tk()
    main_menu(root)
    root.mainloop()


