from tkinter import *
from datetime import * 
import tkinter.messagebox as messagebox
from tkinter import Scrollbar
from warnings import showwarning
from tkinter.filedialog import askopenfilename, asksaveasfilename
import time 


class To_Do_List:
    
    def savefile(self):
        file_path = asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
    
        try:
            with open(file_path, "w") as file:
                # Write ongoing tasks with background color
                file.write("[Ongoing Tasks]\n")
                for i in range(self.frametlist.size()):
                    task = self.frametlist.get(i)
                    bg_color = self.frametlist.itemcget(i, "background")
                    file.write(f"{task}||{bg_color}\n")
            
                # Write completed tasks with background color
                file.write("\n[Completed Tasks]\n")
                for i in range(self.framectlist.size()):
                    task = self.framectlist.get(i)
                    bg_color = self.framectlist.itemcget(i, "background")
                    file.write(f"{task}||{bg_color}\n")
        
            messagebox.showinfo("Success", "Tasks saved successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save tasks: {e}")

    def loadfile(self):
        """Load tasks from a file, restoring background colors."""
        file_path = askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
    
        try:
            with open(file_path, "r") as file:
                lines = file.readlines()
        
            # Clear the current tasks
            self.frametlist.delete(0, END)
            self.framectlist.delete(0, END)
        
            # Parse the file content
            section = None
            for line in lines:
                line = line.strip()
                if line == "[Ongoing Tasks]":
                    section = "ongoing"
                elif line == "[Completed Tasks]":
                    section = "completed"
                elif line:
                    # Split task and background color
                    if "||" in line:
                        task, bg_color = line.rsplit("||", 1)
                    else:
                        task, bg_color = line, "white"  # Default background
                
                    # Add tasks to the appropriate listbox
                    if section == "ongoing":
                        self.frametlist.insert(END, task)
                        self.frametlist.itemconfig(END, background=bg_color)
                    elif section == "completed":
                        self.framectlist.insert(END, task)
                        self.framectlist.itemconfig(END, background=bg_color)
        
            messagebox.showinfo("Success", "Tasks loaded successfully!")
    
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load tasks: {e}")

    def __init__(self):    
        # Initialize the main window
        self.window = Tk()
        self.window.title("Your Task, Your Way")
        self.window.geometry("1500x2800")
        self.window.configure(bg="light yellow")  # Light Yellow background     
        self.window.state("zoomed")
        
        # Create Menu
        self.menu = Menu(self.window)
        self.window.configure(menu=self.menu)
        
        # Menu Options
        self.option1 = Menu(self.menu, tearoff=0)
        self.option2 = Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label="Menu", menu=self.option1)
        self.option1.add_command(label="Exit", command=self.exit1)
        self.option1.add_command(label="Save Tasks", command=self.savefile)
        self.option1.add_command(label="Load Tasks", command=self.loadfile)   
        
        # Create Labels
        # Ongoing Task Label
        self.label = Label(self.window, text="ONGOING TASKS", bg="light yellow", font=("Times New Roman", 20))
        self.label.grid(row=0, column=0, padx=10, pady=10, sticky="nw")
        
        # Completed Task Label
        self.label = Label(self.window, text="COMPLETED TASKS", bg="light yellow", font=("Times New Roman", 20))
        self.label.grid(row=2, column=0, padx=10, pady=0, sticky=" nw")

        # ----------------------------------------------------------------------Create Frames and listbox------------------------------------------------------------------------------------------------------------------
        #Frame for header frame
        self.header_frame = Frame(self.window, bg="light yellow", width=1350)
        self.header_frame.grid(row=0, column=0, padx=10, pady=(40,0), sticky="nw")
        
        Label(self.header_frame, text="Task", bg="light yellow", font=("Times New Roman", 10, "bold"), width=100, anchor="w").pack(side=LEFT)
        Label(self.header_frame, text="Deadline", bg="light yellow", font=("Times New Roman", 10, "bold"), width=30, anchor="e").pack(side=LEFT)
       
        # Frame for displaying tasks
        self.framet = Frame(self.window, bg="white", width=1350, height=300,bd=5)
        self.framet.configure(width =1350,height =300)
        self.framet.pack_propagate(False)
        self.framet.grid(row=1, column=0, padx=10, pady=0, sticky="nw")

        #scrollbar
        scrollbart = Scrollbar(self.framet)
        scrollbart.pack(side = RIGHT ,fill =Y)
        
        self.frametlist = Listbox(self.framet,width = 222,height = 20,yscrollcommand=scrollbart.set)
        self.frametlist.pack(side="left", fill="both") 
        
        scrollbart.config (command =self.frametlist.yview)
        
        self.completed_header_frame = Frame(self.window, bg="light yellow", width=1350)
        self.completed_header_frame.grid(row=2, column=0, padx=10, pady=(40,0), sticky="nw")
        
        
        Label(self.completed_header_frame, text="Task", bg="light yellow", font=("Times New Roman", 10, "bold"), width=100, anchor="w").pack(side=LEFT)
        Label(self.completed_header_frame, text="Deadline", bg="light yellow", font=("Times New Roman", 10, "bold"), width=30, anchor="e").pack(side=LEFT)
        
        # -----------------------------------------------------------------------Frame for displaying completed tasks-------------------------------------------------------------------------------------------------------
        self.framect = Frame(self.window, bg="white", width=1350, height=300,bd=5)
        self.framect.configure(width=1350 ,height=300)
        self.framect.pack_propagate(False)
        self.framect.grid(row=3, column=0, padx=10, pady=10, sticky="w")
        
        scrollbarct = Scrollbar(self.framect)
        scrollbarct.pack(side=RIGHT ,fill =Y)
        
        self.framectlist = Listbox(self.framect,width = 222,height = 20,yscrollcommand=scrollbarct.set)
        self.framectlist.pack(side="left", fill="both")
        
        scrollbarct.config(command=self.framectlist.yview)

        # Create Buttons
        # Add Task Button
        self.button1 = Button(
            self.window, 
            text="Add Task", 
            font=("Comic Sans MS", 10), 
            relief="groove", 
            width=15, 
            height=2,
            command= self.categorization
        )
        self.button1.grid(row=1, column=1, padx=10, pady=0, sticky="n")
        

        # Edit Task Button
        self.button2 = Button(
            self.window, 
            text="Edit Task", 
            font=("Comic Sans MS", 10), 
            relief="groove", 
            width=15, 
            height=2,
            command = self.edit_task
        )
        self.button2.grid(row=1, column=1, padx=10, pady=55, sticky="n")

        # Completed Task Button
        self.button3 = Button(
            self.window, 
            text="Completed", 
            font=("Comic Sans MS", 10), 
            relief="groove", 
            width=15, 
            height=2,
            command =self.validation_n_complete
        )
        self.button3.grid(row=1, column=1, padx=10, pady=110, sticky="n")
        
        #clear Completed Task Button
        self.button4 = Button(
            self.window, 
            text="Clear", 
            font=("Comic Sans MS", 10), 
            relief="groove", 
            width=15, 
            height=2,
            command = self.clearing_command
        )
        self.button4.grid(row=3, column=1, padx=10, pady=5, sticky="n")
        
        # Start the Tkinter event loop
        self.window.mainloop()
    
 
    def exit1(self):
        # Quit the application
        self.window.quit()
        
    def urgent(self):
        pass  # Placeholder for the urgent function
    
    def categorization(self):
        self.categorization1 = Toplevel()
        self.categorization1.title("Choose A Category")
        self.categorization1.geometry("500x250")
        self.categorization1.configure(bg="light yellow")
        self.categorization1.resizable("False","False")

        label = Label(self.categorization1, text="Select a category:", font=("Times New Roman", 12),bg ="light yellow")
        label.pack(pady=10)

    # Create a StringVar to store the selected category
        self.selected_category = StringVar(value="WORK")  # Default selected category

    # Define the categories
        categories = ["WORK", "PERSONAL", "URGENT", "OTHERS"]

    # Create Radiobuttons for each category
        for category in categories:
            category=Radiobutton(
                self.categorization1,
                text=category,
                variable=self.selected_category,  # Bind all buttons to this variable
                value=category,  # Unique value for each category
                bg=self.background(category),
                font=("Times New Roman", 10)
        )
            category.pack(anchor="w", padx=10, pady=5)
        
        self.confirmation= Button(self.categorization1, text="Confirm",bg="white",font =("Aries",10),command =self.twocommand)
        self.confirmation.pack(anchor="w",padx=200,pady=0)
          
    def twocommand(self):
        self.categorization1.destroy()
        self.addTask()
             
    def addTask(self): #remarks
        #Creating small windows
        self.task=Toplevel()
        self.task.geometry("700x430")
        self.task.title = "Remarks"
        self.task.configure(bg="light yellow")
        self.task.resizable("False","False")
        
        #Creating Label and Frame
        label1 =Label(self.task, text="Insert Task",font = ("Times New Roman",15),bg ="light yellow")
        label1.pack(pady=20)

        self.Frame1 = Frame(self.task,bg="light yellow",width = 400 ,height =15)
        self.Frame1.pack()
        
        exampletext = Label (self.task,text = "e.g. Buy Milk...",font = ("Times New Roman",15),bg = "light yellow",fg = "grey")
        exampletext.pack()
        
        self.remarks = Text(
        self.task, 
        bg=self.background(self.selected_category), 
        height=5,  
        width=40    
        )
        self.remarks.pack()  
        
        label2 = Label(self.task,text ="Due Date",font = ("Times New Roman",15))
        label2.pack(pady=60)
      
        button = Button(self.task,text="Done" , command = self.valid_get)
        button.pack(pady=50)
        button.pack(pady=20)
        
        formatDate=Label(self.task, text = "Due Date (YYYY-MM-DD) :",bg = "light yellow",font = ("Times New Roman",10))
        formatDate.place(x=120,y=300)
        formatTime = Label(self.task, text = "Due Time (HH:MM) :",bg ="light yellow",font = ("Times New Roman",10))
        formatTime.place(x=155,y=330)
        

        #Get current time :D
        todaydate = date.today()
        current_time = datetime.now()

        #Get user time 
        self.date = Entry(self.task,width = 10,bg="white")
        self.date.place(x=285,y=300)
        
        self.time = Entry(self.task,width = 5,bg= "white")
        self.time.place(x=285,y=329)        
    #-----------------------------------------------------------------------------Duedate--------------------------------------------------------------------------------------------------------------
    def Duedate_validation(self):
    # Get input values
        input_date = self.date.get().strip()
        input_time = self.time.get().strip()

        # Check if both date and time are provided
        if not input_date or not input_time:
            messagebox.showwarning("Error", "Both date and time must be provided.")
            return False

        try:
            # Parse date and time
            date_obj = datetime.strptime(input_date, "%Y-%m-%d")
            time_obj = datetime.strptime(input_time, "%H:%M")
        
            # Combine date and time
            full_datetime = datetime.combine(date_obj.date(), time_obj.time())
        
            # Check if the date is in the past
            if full_datetime < datetime.now():
                messagebox.showwarning("Error", "Due-date cannot be in the past.")
                return False
            
            return True

        except ValueError:
            messagebox.showwarning("Error", "Invalid format. Please use YYYY-MM-DD for date and HH:MM for time.")
            return False

    def valid_get(self):
        task = self.remarks.get("1.0", END).strip()
        date = self.date.get().strip()
        time = self.time.get().strip()
    
        if not self.validation_remark(task):
            return
        
        if self.Duedate_validation():
            self.get_value(task, date, time)
            self.task.destroy()

    def get_value(self, text1, date, time):
        category = self.selected_category.get()
        index = self.frametlist.size()
        
        task_width = 280
        deadline_width =20
        if len(text1)>200:
            text1.split[-1]
        task_part = text1.ljust(task_width)
        deadline_part = f"{date} {time}".rjust(deadline_width)
        # Format the task with date and time
        formatted_task = f"{task_part}|{deadline_part}"
    
        self.frametlist.insert(END, formatted_task)
        self.frametlist.itemconfig(
            index,
            {'bg': self.background(category)}
        )
        
    def validation_remark(self,task):
        try:
            
            if not task:
                raise ValueError()
                return False
            else:
                return True
        except ValueError :
            messagebox.showwarning("Warning","Please insert a task.")    
            
    def background(self,category):
        
        match category:
            case "WORK":
                return "lightblue"
            case "PERSONAL":
                return "yellow"
            case "URGENT":
                return "red"
            case "OTHERS":
                return "grey"
            case _:
                return None  

            
        #-------------------------------------------------------------------------Editing task -------------------------------------------------------------------------------------------------------------------
    def edit_task(self):
        # First check if any item is selected
        selected = self.frametlist.curselection()
        if not selected:
            messagebox.showwarning("Error", "No line selected. Please choose a line to be edited.")
            return
        
        self.editing = Toplevel()
        self.editing.geometry("500x500")
        self.editing.title("Your Task, Your Way")
        self.editing.configure(bg="white")
        self.editing.resizable("False","False")
    
        label1 = Label(self.editing, text="Change Categrory", font=("Times New Roman", 12))
        label1.pack(pady=10)
        ddefault =self.selected_category.get()
        self.default = StringVar(value=ddefault)
        category1 = ["WORK", "PERSONAL", "URGENT", "OTHERS"]
        for i in category1:
            categorychange = Radiobutton(
                self.editing,
                text = i,
                variable = self.default,
                value = i,
                bg = self.background(i),
                font = ("Times New Roman",10)
                ).pack(padx=10,pady =5,anchor="w")
                
        cat_changes = self.default.get()
        
        label2 = Label(self.editing ,text ="Edit TEXT",font = ("Times New Roman",12))
        label2.place(x=200 ,y=300)
        # Get the current task text
        current_text = self.frametlist.get(selected[0])
        
        label2 = Label(self.editing ,text ="Edit TIME and DATE",font = ("Times New Roman",12))
        label2.place(x=175 ,y=190)
    
        #Create text widget and insert current text
        self.new_text = Text(self.editing, height=5, width=40)
        self.new_text.place(x= 80, y=350)
        self.new_text.insert("1.0", current_text)
        
        exampletext = Label(self.editing,text= "e.g. Buy milk.",bg = "white", font =("Aries",7))
        exampletext.place(x=85,y=330)
        
        label3 = Label(self.editing,text ="Date   :",bg="white")
        label3.place(x= 95,y=250)
        label4 = Label(self.editing,text ="Time  : ",bg="white")
        label4.place(x=270,y=250)
        
        self.new_date = Entry(self.editing,width = 10)
        self.new_date.place(x=140,y= 250)
        
        self.new_time = Entry(self.editing,width = 5)
        self.new_time.place(x=312,y= 250)
        # Add save button
        self.brandnew = Button(
        self.editing,
        text="Save Changes",
        command =lambda: self.save_changes(selected[0])
        )
        self.brandnew.place(x=100 ,y=450)
        
        dbutton = Button(self.editing ,text = "Delete",command = self.delete_and_close)
        dbutton.place(x= 300,y=450)     
            
    def save_changes(self, index):
    # Validate and get new task text
        new_text = self.new_text.get("1.0", END).strip()
        new_date = self.new_date.get().strip()
        new_time = self.new_time.get().strip()

        if not new_text:
            messagebox.showwarning("Error", "Task text cannot be empty.")
            return

        # Get current task to extract original text without the deadline
        current_task = self.frametlist.get(index)
        task_parts = current_task.split('|')
    
        # Define constants
        TASK_WIDTH = 280
        DEADLINE_WIDTH = 20

        if new_date or new_time:  # At least one is provided
            if not (new_date and new_time):  # Check if both are present
                messagebox.showwarning("Error", "Both date and time must be provided.")
                return

            try:
                # Parse date and time
                date_obj = datetime.strptime(new_date, "%Y-%m-%d")
                time_obj = datetime.strptime(new_time, "%H:%M")

                # Combine date and time
                full_datetime = datetime.combine(date_obj.date(), time_obj.time())

                # Check if the date is in the past
                if full_datetime < datetime.now():
                    messagebox.showwarning("Error", "Due date cannot be in the past.")
                    return

                # Format task and deadline
                task_part = new_text[:TASK_WIDTH].ljust(TASK_WIDTH)  # Truncate if too long
                deadline_part = f"{new_date} {new_time}".rjust(DEADLINE_WIDTH)
                formatted_task = f"{task_part}|{deadline_part}"

            except ValueError:
                messagebox.showwarning("Error", "Invalid date/time format. Use YYYY-MM-DD for date and HH:MM for time.")
                return

        else:
            # If no new date/time provided, keep the original deadline if it exists
            if len(task_parts) > 1:
                task_part = new_text[:TASK_WIDTH].ljust(TASK_WIDTH)
                deadline_part = task_parts[1].rstrip()
                formatted_task = f"{task_part}|{deadline_part}"
            else:
                # No original deadline and no new deadline
                task_part = new_text[:TASK_WIDTH].ljust(TASK_WIDTH)
                deadline_part = "".rjust(DEADLINE_WIDTH)
                formatted_task = f"{task_part}|{deadline_part}"

        # Update the task in the list
        self.frametlist.delete(index)
        self.frametlist.insert(index, formatted_task)

        # Update background color
        category = self.default.get()
        self.frametlist.itemconfig(index, {'bg': self.background(category)})

        # Close the editing window
        self.editing.destroy()

    def delete_selected(self):
        selected = self.frametlist.curselection()
        for index in selected[::-1]:  # Reverse to prevent reindexing issues
            self.frametlist.delete(index)
            
    def delete_and_close(self):
        self.delete_selected()
        self.editing.destroy()
    #-------------------------------------------------------------------------Completed task -----------------------------------------------------------------------------------------------------------------------------------
    
    def validation_n_complete(self):
        selected = self.frametlist.curselection()
        if selected:
            result = messagebox.askyesno("Question", "Have you finish your task?")
            if result:
                self.complete_task()
            else:
                pass
        else:
             messagebox.showwarning ("Error","A Task Must Be Selected.")
     
    def complete_task(self):
        
        selected = self.frametlist.curselection()
        current_color = self.frametlist.itemcget(selected[0], 'bg') 
        last_index = self.framectlist.size() 
        try:
            if selected:
            # Get selected task
                task = self.frametlist.get(selected[0])
            # Add to completed listbox
                self.framectlist.insert(END, task)
            # Remove from tasks listbox
                self.frametlist.delete(selected[0])
            #Show validation 
                messagebox.showinfo("Info","Task Has Been Moved Sucessfully")    
            # Colour yeaaaa   
                self.framectlist.itemconfig(last_index, {'bg': current_color})   
            else:
                raise ValueError
        except ValueError:
            messagebox.showwarning ("Error","A Task Must Be Selected.")
            
    #-----------------------------------------------------------------------------Clear ---------------------------------------------------------------------------------------------------------------------
    
    def clearing_command(self):
       
        if self.framectlist.size()>0:
            self.framectlist.delete("0",END)
        else:
            messagebox.showwarning("Error","Please make sure a task has been completed to be removed.")
     
# Run the To Do List Manager
To_Do_List()
