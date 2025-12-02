from tkinter import *
from tkinter import messagebox
import random
import os
import sys

# txt file
def genID(filename, codename):
    file = filename + ".txt"
    
    # Start with 000 if file empty
    if not os.path.exists(file) or os.path.getsize(file) == 0:
        return codename + "000"  
    
    with open(file, "r") as fh:
        last_line = fh.readlines()[-1].rstrip().split(";")
        oldId = last_line[0][2:]  # Extract numeric part from the ID
    
    NID = int(oldId) + 1
    return codename + str(NID).zfill(3)  # Pad ID to always be 3 digits


def write_textfile(filename, data_list):
    """Writes a list of data to a text file."""
    with open(filename + '.txt', 'w') as f:
        for data in data_list:
            # Join data with semicolons and write into file
            f.write(";".join(data) + "\n")
            
def read_textfile(txt):
    data_list = []
    file_exists = os.path.exists(txt + '.txt')
    if file_exists:
        with open(txt + ".txt", "r") as fhand:
            for line in fhand:
                data_list.append(line.rstrip().split(";"))
    return data_list

def get_flashcard_data():
    flashcards = read_flashcards()  # Assuming this returns a dict of flashcard ID to title
    questions = read_questions()    # Assuming this returns a dict of flashcard ID to list of questions
    flashcard_data = {}

    for flashcard_id, title in flashcards.items():
        card_questions = questions.get(flashcard_id, [])
        flashcard_data[flashcard_id] = (title, card_questions)

    return flashcard_data

def read_flashcards():
    flashcards = {}
    data_list = read_textfile("Flashcard")
    for item in data_list:
        flashcard_id, title = item
        flashcards[flashcard_id] = title
    return flashcards

def read_questions():
    questions = {}
    data_list = read_textfile("Question")
    for item in data_list:
        question_id, flashcard_id, term, definition = item
        if flashcard_id not in questions:
            questions[flashcard_id] = []
        questions[flashcard_id].append((term, definition))
    return questions

# tracking progress txt
def read_progress_file(file_name="progress_tracking.txt"):
    progress = {}
    try:
        with open(file_name, "r") as file:
            for line in file:
                flashcard_id, attempts = line.strip().split(",")
                progress[flashcard_id] = int(attempts)
    except FileNotFoundError:
        # If the file doesn't exist, initialize an empty progress dictionary
        with open(file_name, "w"): pass
    return progress

def update_progress(flashcard_id, file_name="progress_tracking.txt"):
    progress = read_progress_file(file_name)
    
    # Increment attempts for the given flashcard set
    if flashcard_id in progress:
        progress[flashcard_id] += 1
    else:
        progress[flashcard_id] = 1
    
    # Write updated progress back to the file
    with open(file_name, "w") as file:
        for flashcard_id, attempts in progress.items():
            file.write(f"{flashcard_id},{attempts}\n")

class Quiz:
    def __init__(self, root):
        self.root = root  # Create the main window
        self.my_window = Toplevel(root)
        self.my_window.configure(bg="lightyellow")
        self.my_window.resizable(False, False)
        self.my_window.attributes("-fullscreen", True)
        self.noCard = 1  # Quantity of cards
        self.flashcard_sets = []
        self.cards = []  # To store all cards
        self.current_set_index = None # Store edited card
        self.questions = read_questions()
        self.selected_flashcard_id = None

        self.main_page()
        self.my_window.mainloop()
        
    def clearScreen(self):
        for widget in self.my_window.winfo_children():
            widget.destroy()

    def main_page(self):

        # Main page frame
        self.frame_mainpage = Frame(self.my_window, bg="lightyellow",highlightthickness=2, highlightbackground="black")
        self.frame_mainpage.pack(pady=100, padx=20, anchor="center")
        

        # Main page Label / Button
        label_head1 = Label(self.frame_mainpage, text="Quizz", fg="black", bg="lightyellow", font=("Comic Sans Ms", 20,"bold"))
        canvas = Canvas(self.frame_mainpage, height=1, width=100, bg="black")
        canvas.create_line(0, 1, 200, 1, fill="black")
        label_main_option = Label(self.frame_mainpage, text="Choose your option : ", fg="black", bg="lightyellow", font=("Comic Sans Ms", 10))
        button_option1 = Button(self.frame_mainpage,text="Create a New Flashcard Set",relief="raised",font=("Cosmic Sans Ms", 10, "bold"),fg="black",bg="Blanched Almond", width=26,command=self.create_flashcard)
        button_option2 = Button(self.frame_mainpage,text="View Created Flashcard Set" , relief="raised" , font=("Cosmic Sans Ms" , 10, "bold") , fg="black" , bg="Blanched Almond",width=26, command=self.view_flashcard)
        button_option3 = Button(self.frame_mainpage,text="Tracking Progress", relief="raised",font=("Cosmic Sans Ms" , 10, "bold") , fg="black" ,bg="Blanched Almond", width=26, command=self.tracking_progress)
        button_option4 = Button(self.frame_mainpage,text="Quiz", relief="raised",font=("Cosmic Sans Ms" , 10, "bold") , fg="black" ,bg="Blanched Almond", width=10, command=self.Quiz)
        button_option5_Exit = Button(self.frame_mainpage, text="Close App", font=("Cosmic Sans Ms", 10, "bold"), fg="black", bg="lightsalmon", width=26, command=self.returnMenu)

        # Grid widget
        label_head1.grid(row=0, column=0, padx=5, pady=10, sticky="ew")
        canvas.grid(row=1, column=0, pady=1, padx=10, sticky="ew")
        label_main_option.grid(row=3, column=0, pady=5, padx=20)
        button_option1.grid(row=4, column=0, pady=10, padx=25)
        button_option2.grid(row=5, column=0, pady=10, padx=25)
        button_option3.grid(row=6, column=0, pady=10, padx=25)
        button_option4.grid(row=7, column=0, pady=10, padx=25)
        button_option5_Exit.grid(row=8, column=0, pady=10, padx=25)
        Label(self.frame_mainpage, text=" ", bg="lightyellow").grid(row=9, column=0)        

    def returnMenu(self):
        self.clearScreen()  # Clear the quiz page
        sys.exit()

    def create_flashcard(self):
        self.clearScreen()
       
        # Frame
        self.frame_create_flashcard = Frame(self.my_window, bg="lightyellow")
        self.frame_create_flashcard.pack(pady=10, padx=10, anchor="nw")

        # Label , Entry
        label_create = Label(self.frame_create_flashcard,text="Create a New Flashcard Set",fg="black",bg="lightyellow",font=("Comic Sans Ms", 30,"bold"),)
        label_create.grid(row=0,column=0,padx=480,pady=20,sticky="w")
        self.entry_title = Entry(self.frame_create_flashcard, font=("Arial", 14), width=50, bg="white", relief="groove")
        self.entry_title.grid(row=1,column=0,pady=0,padx=480,sticky="w")
        label_title = Label(self.frame_create_flashcard,text="Enter a title, like \"Mathematics - Chapter 3: Probability\"",fg="grey",bg="lightyellow",font=("Comic Sans Ms", 10),)
        label_title.grid(row=2, column=0 , pady=1 , padx=480 ,sticky="w")

        # Scroll Canvas
        self.canvas = Canvas(self.my_window, bg="lightyellow", highlightthickness=0)
        self.scrollbar = Scrollbar(self.my_window, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg="lightyellow")
        # Add frame to canvas
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        # Pack canvas and scrollbar
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        # Bind the scroll region
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        # Initial card
        for _ in range(3):
            self.add_card()

        # Create button which at bottom
        self.frame_createButton = Frame(self.scrollable_frame, bg="lightyellow")
        self.frame_createButton.pack(pady=10 , padx=15)
        self.create_button = Button(self.frame_createButton , bg="salmon" , text="Create" , fg="black" , font=("Comic Sans Ms" , 10),command = self.created_card, width=20, height=2)
        self.create_button.grid(row=0 , column=1)
        
    def add_card(self):
        
        if self.noCard > 10:
            messagebox.showerror("Error", "You cannot add more than 10 card in a flashcard set")
            return

        # Card Frame
        card_frame = Frame(self.scrollable_frame, bg="lightyellow", highlightthickness=1, highlightbackground="grey")
        card_frame.pack(pady=10, padx=425)
        
        # Widgets inside card
        label_term = Label(card_frame, text=f" {self.noCard}", fg="black", bg="lightyellow", font=("Comic Sans Ms", 15))
        canvas = Canvas(card_frame, height=1, width=665, bg="black")
        canvas.create_line(0, 1, 200, 1)
        text_term = Text(card_frame, font=("Arial", 10), height=3, width=35, bg="white")
        label_term_example = Label(card_frame, text="Enter a term", fg="grey", bg="lightyellow", font=("Comic Sans Ms", 10))
        text_definition = Text(card_frame, font=("Arial", 10), height=3, width=45, bg="white")
        label_definition_example = Label(card_frame, text="Enter definition", fg="grey", bg="lightyellow", font=("Comic Sans Ms", 10))
        delete_button = Button(card_frame,bg="salmon",text="Delete",fg="black",command=lambda cf=card_frame: self.delete_card(cf) , font=("Comic Sans Ms", 8))
        add_button = Button(card_frame, bg="#D0F0C0", text="Add", fg="black", command=self.add_card ,font=("Comic Sans Ms", 8))
       
       # Grid widgets inside card
        label_term.grid(row=0, column=0, pady=5, padx=10, sticky="w")
        canvas.grid(row=1, column=0, pady=5, padx=10, sticky="w")
        text_term.grid(row=3, column=0, pady=1, padx=15, sticky="w")
        label_term_example.grid(row=4, column=0, pady=1, padx=13, sticky="w")
        text_definition.place(x="355",y="60")
        label_definition_example.place(x="353",y="114")
        delete_button.place(x="618" , y="12")
        add_button.place(x="565" , y="12")

        # Update card detail to list
        self.cards.append((card_frame, text_term, text_definition))
        self.noCard += 1

        # Replace create button if card is added
        try:
            if hasattr(self, "frame_createButton"):
                self.frame_createButton.pack_forget()
                self.frame_createButton.pack(pady=10, padx=15)
        except TclError:
            pass  # Ignore if the widget does not exist
    
    def delete_card(self, card_frame):
        response = messagebox.askyesno("Confirmation", "Are you sure you want to delete this card ?")
        if response:
            # Remove card from list
            for card in self.cards:
                if card[0] == card_frame:
                    self.cards.remove(card)
                    break
            card_frame.destroy()

            # Decrease card count
            self.noCard -= 1
        
            # Update the card number
            for idx, card in enumerate(self.cards):
                card[0].children['!label'].config(text=f" {idx + 1}") 
            
            # Minimum noCard to create a flashcard set
            if len(self.cards) < 2:
                 messagebox.showerror("Error", "You cannot delete the card. A flashcard set must have at least two card!")
                 self.add_card()  # Automatic add a new card to ensure at least one card is present
                 return
        else :
            return 

    def created_card(self):
        response = messagebox.askyesno("Confirmation", "Are you sure you want to create this flashcardset?")
        if response:
            title = self.entry_title.get() # Get user input
            if not title.strip():
                messagebox.showerror("Error", "Flashcard set title cannot be empty!")
                return
            
            for card in self.cards:
                term = card[1].get("1.0", "end-1c").strip()
                definition = card[2].get("1.0", "end-1c").strip()
                if not term or not definition:
                    messagebox.showerror("Error", "Both term and definition are required!")
                    return
                
            # Save flashcard set into list
            flashcard_set = (title, [(term.get("1.0", "end-1c").strip(), definition.get("1.0", "end-1c").strip()) for _, term, definition in self.cards])
            self.flashcard_sets.append(flashcard_set)
            # Generate new IDs for Card.txt and Question.txt
            card_id = genID("Flashcard", "FC")  # Use fc generate card id
            # Save to Card.txt (with id, name)
            try:
                with open('Flashcard.txt', 'a') as card_file:
                    card_file.write(f"{card_id};{title}\n")  # Write ID and title to Card.txt

                # Save to Question.txt (with questionid, id, term, definition)
                for question_id, (term, definition) in enumerate(flashcard_set[1], 1):
                    question_id_str = genID("Question", "QS")  # Generate Question ID using QS
                    with open('Question.txt', 'a') as question_file:
                        question_file.write(f"{question_id_str};{card_id};{term};{definition}\n")  # Write question ID, card ID, term, and definition

                messagebox.showinfo("Information", "Your flashcard set has been saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"An error occurred while saving the flashcard set: {e}")

            # Reset card
            self.cards = []
            self.noCard = 1
        else:
            return
        
        self.clearScreen()
        self.main_page()
    
    def view_flashcard(self):
        # Read flashcard data from Flashcard.txt
        flashcard_sets = read_textfile("Flashcard")  

        # Check if there are no flashcards available
        if not flashcard_sets:
            messagebox.showerror("Error", "There are no flashcards available. Please create at least one flashcard set first.")
            return

        self.clearScreen()
        
        # Frame for flashcards
        frame_viewHeader = Frame(self.my_window, bg="lightyellow")
        frame_viewHeader.pack(padx=10, pady=10)
        self.canvas = Canvas(self.my_window, bg="lightyellow", highlightthickness=0)
        self.scrollbar = Scrollbar(self.my_window, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg="lightyellow")
        frame_sets = Frame(self.scrollable_frame, bg="lightyellow")
        frame_sets.pack(padx=580, pady=1)
        
        # Back button
        button_back = Button(self.my_window, text="\u2190", font=("Comic Sans Ms", 10), fg="black", bg="salmon", command=self.Gomain_page, width=5)
        button_back.place(x="20", y="18")
    
        # Header Labels
        label_header_view1 = Label(frame_viewHeader, text="Flashcard Sets have been Created", font=("Comic Sans Ms", 30,"bold"), fg="black", bg="lightyellow")
        label_header_view1.pack(pady=50)
           
        # Add frame to canvas
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        # Display each flashcard set as a button
        
        for idx, flashcard in enumerate(flashcard_sets):
            # Check that each entry has at least 2 elements (id and title)
            if len(flashcard) < 2:
                continue  # Skip if it's malformed
            id, title = flashcard  # Unpack only if it has two elements (ID, Title)
        
            # Create button for each flashcard
            button_flashcard = Button(frame_sets,text=f"Flashcard Set {idx + 1}: {title}",width=30, height=2, font=("Comic Sans Ms", 15),fg="black",bg="Blanched Almond",command=lambda id=id, title=title: self.view_flashcard_set(id, title))
            button_flashcard.grid(row=idx, column=0, padx=5, pady=5)

    def view_flashcard_set(self, flashcard_id, title):
        self.current_set_index = flashcard_id  

        # Read questions related to the selected flashcard set from Question.txt
        questions = read_textfile("Question")
        card_questions = [q[2:] for q in questions if q[1] == flashcard_id]  # Filter by flashcard ID

        # Check if no cards are associated with the selected flashcard set
        if not card_questions:
            messagebox.showerror("Error", "No cards available in this flashcard set.")
            return

        self.clearScreen()

        # Frame
        frame_view = Frame(self.my_window, bg="lightyellow")
        frame_view.pack(padx=10, pady=20)
    
        # Display the flashcard set title
        deleteAll = Button(self.my_window, bg="Beige", fg="black", font=("Comic Sans Ms",15),width=30, height=1, relief="raised" , text=f"Delete Flashcard Set '{title}'" , command=self.delete_set)
        deleteAll.place(x="580", y="45")
        space1 = Label(frame_view, text=" ", bg="lightyellow")
        space1.grid(row=0, column=0, pady=30)
        label_title = Label(frame_view, text=f"Viewing Flashcards: {title}", font=("Comic Sans Ms", 25), fg="black", bg="lightyellow")
        label_title.grid(row=1, column=0, pady=1)
        label_info = Label(frame_view, text="Double click the card to edit term & definition or delete card", font=("Comic Sans Ms", 15), bg="lightyellow", fg="grey")
        label_info.grid(row=2, column=0, pady=1)

        # Back button
        button_back = Button(self.my_window, text="\u2190", font=("Comic Sans Ms", 10), fg="black", bg="salmon", command=self.view_flashcard, width=5)
        button_back.place(x="20", y="18")

        # Scroll Canvas
        self.canvas = Canvas(self.my_window, bg="lightyellow", highlightthickness=0)
        self.scrollbar = Scrollbar(self.my_window, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg="lightyellow")
    
        # Add frame to canvas
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        # Display all cards in the set
        for idx, (term, definition) in enumerate(card_questions):
            frame_card = Frame(self.scrollable_frame, bg="lightyellow", highlightthickness=1, highlightbackground="grey", padx=10, pady=10)
            frame_card.pack(padx=610, pady=15)

            # Term and definition Label
            label_term = Label(frame_card, text=f"Term {idx + 1}:", font=("Comic Sans Ms", 15), fg="black", bg="lightyellow")
            term_label = Label(frame_card, text=f"{term}", font=("Comic Sans Ms", 14), fg="black", bg="lightyellow", wraplength=300)
            label_definition = Label(frame_card, text=f"Definition:", font=("Comic Sans Ms", 15), fg="black", bg="lightyellow")
            definition_label = Label(frame_card, text=f"{definition}", font=("Comic Sans Ms", 14), fg="black", bg="lightyellow", wraplength=300)

            # Pack / Grid
            label_term.grid(row=0, column=0, padx=10, pady=5, sticky="w")
            term_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
            label_definition.grid(row=0, column=3, padx=10, pady=5, sticky="w")
            definition_label.grid(row=1, column=3, padx=10, pady=5, sticky="w")

            # Pass index when double-click to edit the card
            frame_card.bind("<Double-Button-1>", lambda event, flashcard_id=flashcard_id, i=idx, title=title: self.edit_card(flashcard_id, i, title))
    
        # Add button which at bottom
        self.frame_addButton = Frame(self.scrollable_frame, bg="lightyellow")
        self.frame_addButton.pack(pady=10 , padx=15)
        self.addbutton = Button(self.frame_addButton , bg="#D0F0C0" , text="Add" , fg="black" , font=("Comic Sans Ms" , 10),command=lambda: self.view_add(flashcard_id, title), width=10, height=1)
        self.addbutton.grid(row=0 , column=1)

    def edit_card(self, flashcard_id, card_index, title):
        flashcard_data = get_flashcard_data()  # Get all flashcard data

        if flashcard_id not in flashcard_data:
            messagebox.showerror("Error", "Flashcard set not found.")
            return

        title, card_questions = flashcard_data[flashcard_id]
    
        # Fetch the term and definition for the selected card
        if card_index >= len(card_questions):
            messagebox.showerror("Error", "Card index out of range.")
            return
    
        term, definition = card_questions[card_index]

        self.clearScreen()

        # Frame for editing
        edit_frame = Frame(self.my_window, bg="lightyellow")
        edit_frame.pack(pady=10, padx=20, anchor="nw")
        edit_card_frame = Frame(self.my_window, bg="lightyellow" ,highlightthickness=1, highlightbackground="grey")
        edit_card_frame.pack(pady=10, padx=480, anchor="nw")
    
        # Header (Label)
        spaced = Label(edit_frame, text = " ", bg="lightyellow")
        spaced.grid(row=0, column=0)
        label_edit = Label(edit_frame, text=f"Editing card from set {title}", fg="black", bg="lightyellow", font=("Comic Sans Ms", 30))
        label_edit.grid(row=1, column=0, padx=500, pady=20, sticky="nw")

        # Back button to go back to the flashcard view
        button_back = Button(self.my_window, text="\u2190", font=("Comic Sans Ms", 10), fg="black", bg="salmon", command=lambda: self.view_flashcard_set(self.current_set_index, title), width=5)
        button_back.place(x="20", y="18")

        # Edit term
        label_term = Label(edit_card_frame, text="Term : ", font=("Comic Sans Ms", 20), fg="black", bg="lightyellow")
        label_term.grid(row=0, column=0, padx=14, pady=5, sticky="w")
        entry_term = Text(edit_card_frame, font=("Arial", 14), height=4, width=40, bg="white", relief="groove")
        entry_term.insert("1.0", term)
        entry_term.grid(row=1, column=0, padx=14, pady=1, sticky="w")
        # Edit definition
        label_definition = Label(edit_card_frame, text="Definition : " ,font=("Comic Sans Ms", 20), fg="black", bg="lightyellow")
        label_definition.grid(row=3, column=0, padx=14, pady=1, sticky="w")
        entry_definition = Text(edit_card_frame, font=("Arial", 14), height=4, width=46, bg="white", relief="groove")
        entry_definition.insert("1.0", definition)
        entry_definition.grid(row=4, column=0, padx=14, pady=5, sticky="w")
        # Space only for design 
        space_label1 = Label(edit_card_frame, bg="lightyellow", text=" ")
        space_label1.grid(row=5, column=0, pady=0)
        space_label3 = Label(edit_card_frame, bg="lightyellow", text=" ")
        space_label3.grid(row=2, column=0, padx=10)

        # Save button
        save_button = Button(self.my_window,text="Save",  fg="black",bg="salmon", command=lambda: self.save_edited_card(flashcard_id, card_index, entry_term.get("1.0", "end-1c"), entry_definition.get("1.0", "end-1c"),title), width=20, height=2)
        save_button.place(x="830", y="560")
        # Delete button
        delete_button = Button(self.my_window, text="Delete", fg="black", bg="salmon",width=20, height=2, command=lambda: self.edit_delete(flashcard_id, card_index, title))
        delete_button.place(x="510" , y="560")

    def save_edited_card(self, flashcard_id, card_index, term_entry, definition_entry, title):
        response = messagebox.askyesno("Confirmation", "Are you sure you want to save the card?")
        if response:
            # Get values from entry widgets
            edited_term = term_entry.strip()
            edited_definition = definition_entry.strip()

            # Check if both term and definition are filled
            if not edited_term or not edited_definition:
                messagebox.showerror("Error", "Both term and definition must be filled.")
                return

            try:
                # Read the Question.txt file manually
                questions = read_textfile("Question")

                # Collect all questions that belong to the flashcard_id
                flashcard_questions = [
                    (idx, question)
                    for idx, question in enumerate(questions)
                    if question[1] == flashcard_id
                ]

                # Ensure the card_index is within the bounds of the questions for the flashcard_id
                if card_index >= len(flashcard_questions):
                    messagebox.showerror("Error", "Invalid card index.")
                    return

                # Get the actual question and update it with new term and definition
                question_idx, question = flashcard_questions[card_index]
                question_id = question[0]  # The question ID (e.g., QS001)
            
                # Update the question with the new term and definition
                updated_questions = []
                for idx, question in enumerate(questions):
                    if idx == question_idx:
                        updated_questions.append((question_id, flashcard_id, edited_term, edited_definition))
                    else:
                        updated_questions.append(question)

                # Write the updated questions back to the file
                write_textfile("Question", updated_questions)
                messagebox.showinfo("Success", "Card updated successfully.")
                self.view_flashcard_set(flashcard_id, title)
            except Exception as e:
                messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

    def edit_delete(self, flashcard_id, card_index, title):
        response = messagebox.askyesno("Confirmation", "Are you sure you want to delete this card?")
        if response:
            try:
                # Read the Question.txt file manually
                questions = read_textfile("Question")

                # Collect all questions that belong to the flashcard_id
                flashcard_questions = [
                    (idx, question)
                    for idx, question in enumerate(questions)
                    if question[1] == flashcard_id
                ]

                # Ensure the card_index is within the bounds of the questions for the flashcard_id
                if card_index >= len(flashcard_questions):
                    messagebox.showerror("Error", "Invalid card index.")
                    return
                
                # Ensure al least 2 card in flashcard set
                if len(flashcard_questions) <= 2:
                    messagebox.showerror("Error", "You cannot delete this card , a flashcard set must al least two card inside")
                    return
                
                # Get the actual question to delete using the provided card_index
                question_idx, question = flashcard_questions[card_index]

                # Remove the question (by index)
                updated_questions = [
                    question for idx, question in enumerate(questions) if idx != question_idx
                ]

                # Write the updated questions back to the file
                write_textfile("Question", updated_questions)

                messagebox.showinfo("Success", "Card deleted successfully.")
                self.view_flashcard_set(flashcard_id, title)  # back  flashcard_set_view
            except Exception as e:
                messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")
    
    def view_add(self, flashcard_id, title):
        # Read the Question.txt file manually
        questions = read_textfile("Question")
        # Count the number of cards in the flashcard set
        flashcard_questions = [q for q in questions if q[1] == flashcard_id]
        # Check if the number of cards is already 10
        if len(flashcard_questions) >= 10:
            messagebox.showerror("Error", "This flashcard set already contains 10 cards. You cannot add more.")
            return

        response = messagebox.askyesno("Comfirmation" , "Are you sure you want to add a card ?")
        if response:       
            self.clearScreen()

            # Frame for adding card
            add_frame = Frame(self.my_window, bg="lightyellow")
            add_frame.pack(pady=10, padx=20, anchor="nw")
            add_card_frame = Frame(self.my_window, bg="lightyellow" ,highlightthickness=1, highlightbackground="grey")
            add_card_frame.pack(pady=10, padx=480, anchor="nw")
    
            # Header (Label)
            spaced = Label(add_frame, text = " ", bg="lightyellow")
            spaced.grid(row=0, column=0)
            label_edit = Label(add_frame, text=f"Adding card to {title}", fg="black", bg="lightyellow", font=("Comic Sans Ms", 30))
            label_edit.grid(row=1, column=0, padx=500, pady=20, sticky="nw")

            # Add term
            label_term = Label(add_card_frame, text="Term : ", font=("Comic Sans Ms", 20), fg="black", bg="lightyellow")
            label_term.grid(row=0, column=0, padx=14, pady=5, sticky="w")
            entry_term = Text(add_card_frame, font=("Arial", 14), height=4, width=40, bg="white", relief="groove")
            entry_term.grid(row=1, column=0, padx=14, pady=1, sticky="w")
            
            # Add definition
            label_definition = Label(add_card_frame, text="Definition : " ,font=("Comic Sans Ms", 20), fg="black", bg="lightyellow")
            label_definition.grid(row=3, column=0, padx=14, pady=1, sticky="w")
            entry_definition = Text(add_card_frame, font=("Arial", 14), height=4, width=46, bg="white", relief="groove")
            entry_definition.grid(row=4, column=0, padx=14, pady=5, sticky="w")
            # Space only for design 
            space_label1 = Label(add_card_frame, bg="lightyellow", text=" ")
            space_label1.grid(row=5, column=0, pady=0)
            space_label3 = Label(add_card_frame, bg="lightyellow", text=" ")
            space_label3.grid(row=2, column=0, padx=10)

            # Save button
            save_button = Button(self.my_window,text="Save",  fg="black",bg="salmon", command=lambda: self.save_add_card(flashcard_id, entry_term.get("1.0", "end-1c"), entry_definition.get("1.0", "end-1c"),title), width=20, height=2)
            save_button.place(x="830", y="560")
        else:
            return

    def save_add_card(self, flashcard_id, term_entry, definition_entry, title):
        response = messagebox.askyesno("Confirmation", "Are you sure you want to save the new card?")
        if response:
            # Get values from entry widgets
            new_term = term_entry.strip()
            new_definition = definition_entry.strip()

            # if both term or definition empty
            if not new_term or not new_definition:
                messagebox.showerror("Error", "Both term and definition must be filled.")
                return

            try:
                # Read the Question.txt file manually
                questions = read_textfile("Question")

                # Add the new card to the questions list for the given flashcard_id
                new_question_id = f"QS{len(questions) + 1:03d}"  # Generate a new unique question ID
                questions.append((new_question_id, flashcard_id, new_term, new_definition))

                # Write the updated questions back to txt file
                write_textfile("Question", questions)

                messagebox.showinfo("Success", "New card added successfully.")
                self.view_flashcard_set(flashcard_id, title)  # Redirect back to flashcard set view
            except Exception as e:
                messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

    def delete_set(self):
        response = messagebox.askyesno("Confirmation", "Are you sure you want to delete this flashcard set.")
        if response:
            try:
                # Read flashcard data and questions
                flashcards = read_textfile("Flashcard")
                questions = read_textfile("Question")

                # Get the current flashcard set index
                flashcard_id = self.current_set_index
                # Filter out the selected flashcard set
                updated_flashcards = [fc for fc in flashcards if fc[0] != flashcard_id]

                # Filter out questions related to the selected flashcard set
                updated_questions = [q for q in questions if q[1] != flashcard_id]

                write_textfile("Flashcard", updated_flashcards)
                write_textfile("Question", updated_questions)

                if not updated_flashcards: # if no more set in file
                    messagebox.showinfo("Notice", "No more flashcardset . Returning to main page.")
                    self.Gomain_page() 
                else:
                    messagebox.showinfo("Success", "Flashcard set deleted successfully.")
                    self.view_flashcard() 
            except Exception as e:
                messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

    def Gomain_page(self):
        self.clearScreen()
        self.main_page()

    def Quiz(self):
        # Read from file , if no set inside return
        flashcard_sets = read_textfile("Flashcard")  
        if not flashcard_sets:
            messagebox.showerror("Error", "There are no flashcards available. Please create at least one flashcard set first.")
            return
        self.clearScreen()

        # Back button
        button_back = Button(self.my_window, text="\u2190", font=("Comic Sans Ms", 10), fg="black", bg="salmon", command=self.Gomain_page, width=5)
        button_back.place(x="20", y="18")
        
        # Frame
        quizFrame = Frame(self.my_window, bg="lightyellow")
        quizFrame.pack(padx=10, pady=35)
        self.canvas = Canvas(self.my_window, bg="lightyellow", highlightthickness=0)
        self.scrollbar = Scrollbar(self.my_window, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg="lightyellow")
        quiz_card_set = Frame(self.scrollable_frame, bg="lightyellow")
        quiz_card_set.pack(padx=580, pady=10)

        # Label
        label_select = Label(quizFrame, bg="lightyellow", fg="black", text="Select flashcard set you want to do quiz", font=("Comic Sans Ms",30,"bold"))
        label_select.grid(row=0, column=0)

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

         # Display each flashcard set as a button
        for idx, flashcard in enumerate(flashcard_sets):
            # Check that each entry has at least 2 elements (id and title)
            if len(flashcard) < 2:
                continue  # Skip if it's malformed  
            id, title = flashcard  # Unpack only if it has two elements (ID, Title)
        
            # Create button for each flashcard
            button_flashcard = Button(quiz_card_set,text=f"Flashcard Set {idx + 1}: {title}",width=30, height=2, font=("Comic Sans Ms", 15),fg="black",bg="Blanched Almond", command=lambda title=title :self.startQuiz_top(title)) # pass flashcard id
            button_flashcard.grid(row=idx, column=0, padx=5, pady=5)

    def startQuiz_top(self,title):
        top = Toplevel(self.my_window)
        top.title("Quiz Window")
        top.geometry("730x350")
        top.config(bg="lightyellow")
        top.resizable(False, False) # prevent adjust window size

        main_width = self.my_window.winfo_width()
        main_height = self.my_window.winfo_height()
        top_width = 750
        top_height = 350

        # Calculate the x and y position to center top window
        x = self.my_window.winfo_x() + (main_width // 2) - (top_width // 2)
        y = self.my_window.winfo_y() + (main_height // 2) - (top_height // 2)
        # Set position of the top window
        top.geometry(f"{top_width}x{top_height}+{x}+{y}")
        
        # Frame
        frameHeader = Frame(top, bg="lightyellow")
        frameHeader.pack(padx=10, pady=25)
        frameMode = Frame(top, bg="lightyellow")
        frameMode.pack(padx=5, pady=10)
        frameExplain = Frame(top, bg="lightyellow")
        frameExplain.pack(padx=5, pady=10)
        
        # Label / Button for select mode
        labelheader = Label(frameHeader, text="Starting quiz for FlashcardSet : ", font=("Comic Sans Ms", 30),bg="lightyellow", fg="black")
        labeltitle = Label(frameHeader, text=f"{title}",font=("Comic Sans Ms",30),fg="salmon", bg="lightyellow")
        labelselect = Label(top, text="Select your mode", font=("Comic Sans Ms", 10),bg="lightyellow", fg="black")
        button_easy = Button(frameMode, text="Easy" , bg="beige", fg="black", font=("Comic Sans Ms",12), relief = "groove", height=2, width=10, command=self.Eselect_mode)
        button_hard = Button(frameMode, text="Hard", bg="beige", fg="black", font=("Comic Sans Ms",12), relief="groove",height=2, width=10, command=self.Hselect_mode)
        label_explainEasy = Label(frameExplain, text="In Easy mode, you will answer with multiple-choice questions." , bg="lightyellow", fg="grey", font=("Comic Sans Ms",15))
        label_explainHard = Label(frameExplain, text="In Hard mode, you will answer with timer and fill in blank questions." ,bg="lightyellow", fg="grey", font=("Comic Sans Ms",15))

        # Pack / grid
        labelheader.grid(row=0, column=0, sticky="n")
        labeltitle.grid(row=1, column=0, sticky="n")
        labelselect.place(x="308", y="160")
        button_easy.grid(row=1, column=0, padx=20)
        button_hard.grid(row=1, column=1, padx=20)
        label_explainEasy.grid(row=2, column=0, sticky="w", padx=20)
        label_explainHard.grid(row=3, column=0, sticky="w", padx=20)

        top.transient(self.my_window)  
        top.grab_set()  

        # Get the flashcard ID for the selected title
        flashcards = read_textfile("Flashcard")
        self.selected_flashcard_id = None
    
        # Find the flashcard ID matching the title
        for card in flashcards:
            if len(card) >= 2:  # Make sure we have both ID and title
                card_id, card_title = card
                if card_title == title:
                    self.selected_flashcard_id = card_id
                    break

    def Eselect_mode(self):
        response = messagebox.askyesno("Confirmation", "Are you sure you want start easy mode quiz ?")
        if response: 
            self.clearScreen()
    
            # 3 , 2 , 1 to start
            self.ready_start = 4
            self.readyLabel = Label(self.my_window, text=f"{self.ready_start}", font=("Comic Sans Ms",50),fg="red", bg="lightyellow")
            self.readyLabel.pack(pady=175, padx=20)
            self.Easyupdate_readytime()

        else:
            return

    def Easyupdate_readytime(self):
        if self.ready_start >=2:
            self.ready_start -= 1
            self.readyLabel.config(text=f"{self.ready_start}")
            self.my_window.after(1000, self.Easyupdate_readytime) # after 1 second , update
        # display start :)
        elif self.ready_start == 1:
            self.ready_start -= 1
            self.readyLabel.config(text="Start ! \n Good Luck :)")
            self.my_window.after(1000, self.start_easyQuiz)

    def start_easyQuiz(self):
        self.clearScreen()

        # Get questions for the selected flashcard
        questions_data = read_textfile("Question")
        current_questions = []
        all_definitions = []  # store all answers

        for item in questions_data:
            if len(item) >= 4:
                question_id, flashcard_id, term, definition = item
                if flashcard_id == self.selected_flashcard_id:
                    current_questions.append((term, definition))
                    all_definitions.append(definition)  # only add definitions from the same flashcard set

        # Initialize quiz state
        self.current_question_index = 0
        self.score = 0
        self.total_questions = len(current_questions)

        # Question Frame
        self.quiz_frame = Frame(self.my_window, bg="lightyellow", highlightthickness=1, highlightbackground="black")
        self.quiz_frame.pack(padx=20, pady=100)
        
        # Label
        self.progress_label = Label(self.quiz_frame,text=f"Question {self.current_question_index + 1}/{self.total_questions}",font=("Comic Sans Ms", 14,"bold"),bg="lightyellow")
        self.progress_label.pack(pady=20,padx=20)
        self.question_label = Label(self.quiz_frame,wraplength=500,font=("Comic Sans Ms", 16),bg="lightyellow")
        self.question_label.pack(pady=20,padx=20)

        # Radio button
        self.answers_frame = Frame(self.quiz_frame, bg="lightyellow")
        self.answers_frame.pack(pady=10,padx=20)
        self.radio_buttons = []
        
        self.selected_answer = StringVar() # string variable that can be used to store and retrieve text values

        # Submit / Next button
        self.submit_button = Button(self.my_window,text="Submit Answer",font=("Comic Sans Ms", 12),bg="salmon",command=self.check_answer, width=20, height=2)
        self.submit_button.place(x="545", y="510")
        self.next_button = Button(self.my_window,text="Next Question",font=("Comic Sans Ms", 12),bg="salmon",command=self.next_question,state=DISABLED ,width=20, height=2)
        self.next_button.place(x="775", y="510")

        # Store question and answer
        self.current_questions = current_questions
        self.all_definitions = all_definitions

        self.show_question()

    def show_question(self):
        # if still have question
        if self.current_question_index >= len(self.current_questions):
            self.show_final_score()
            return

        # Clear previous radio buttons
        for rb in self.radio_buttons:
            rb.destroy()
        self.radio_buttons = []  # Reset list

        # Get current question
        term, self.correct_answer = self.current_questions[self.current_question_index]

        # Update progress label
        self.progress_label.config(text=f"Question {self.current_question_index + 1}/{self.total_questions}")

        # Display question (term)
        self.question_label.config(text=f"What is definition of:\n{term}")

        # wrong answer from same flashcard set
        wrong_answers_pool = [d for d in self.all_definitions if d != self.correct_answer]
        # at least 3 wrong in pool
        wrong_answers = random.sample(wrong_answers_pool, min(3, len(wrong_answers_pool)))
        # Combine all wrong and correct in list
        self.answers = [self.correct_answer] + wrong_answers
        random.shuffle(self.answers)

        # Create radio buttons for answers
        for answer in self.answers:
            rb = Radiobutton(self.answers_frame,text=answer,variable=self.selected_answer,value=answer,font=("Comic Sans Ms", 12),bg="lightyellow",anchor="w")
            rb.pack(fill="x", padx=20, pady=5, anchor="w")
            self.radio_buttons.append(rb)

        # Reset selected answer
        self.selected_answer.set("")

        #reset button after new question
        self.submit_button.config(state=NORMAL)
        self.next_button.config(state=DISABLED)
    
    def check_answer(self):
        if not self.selected_answer.get():
            messagebox.showwarning("Warning", "Please select an answer!")
            return
    
        # Disable submit button and radio buttons
        self.submit_button.config(state=DISABLED)
        for rb in self.radio_buttons:
            rb.config(state=DISABLED)

        selected = self.selected_answer.get()

        # update score if correct
        if selected == self.correct_answer:
            self.score += 1

        # Enable next button
        self.next_button.config(state=NORMAL)

    def next_question(self):

        self.current_question_index += 1

        if self.current_question_index < self.total_questions:
            self.show_question()
        else:
            self.show_final_score()

    def show_final_score(self):
        self.clearScreen()
        
        # Update progress for completed flashcard set
        update_progress(self.selected_flashcard_id)

        final_frame = Frame(self.my_window, bg="lightyellow", highlightthickness=2, highlightbackground="black")
        final_frame.pack(expand=True, anchor="center")

        # Final score display
        labelfinal1 = Label(final_frame,text="Quiz Complete !",font=("Comic Sans Ms", 24, "bold"),bg="lightyellow")
        Labelfinal2 = Label(final_frame, text=f"Your final score: {self.score}/{self.total_questions}",font=("Comic Sans Ms", 20),bg="lightyellow")
        
        # Grid
        labelfinal1.grid(row=0, column=0, sticky="n", pady=20, padx=20)
        Labelfinal2.grid(row=1, column=0, sticky="n", padx=20)

        # Calculate percentage
        if self.total_questions > 0:
            percentage = (self.score / self.total_questions) * 100
        else:
            percentage = 0

        labelPercentage = Label(final_frame, text=f"Percentage: {percentage:.1f}%",font=("Comic Sans Ms", 20),bg="lightyellow")
        labelPercentage.grid(row=2, column=0, sticky="n", padx=20)

        # Return to main menu button
        Button(final_frame,text="Back to Main Menu",font=("Comic Sans Ms", 14),bg="salmon",command=self.Gomain_page ).grid(row=3, column=0, sticky="n", pady=30)


    def Hselect_mode(self):
        response = messagebox.askyesno("Confirmation", "Are you sure you want start hard mode quiz ?")
        if response: 
            self.clearScreen()
            # 3 , 2 , 1 to start
            self.ready_start = 4
            self.readyLabel = Label(self.my_window, text=f"{self.ready_start}", font=("Comic Sans Ms",50),fg="red", bg="lightyellow")
            self.readyLabel.pack(pady=175, padx=20)
            self.Hardupdate_readytime()
        else :
            return

    def Hardupdate_readytime(self):
        if self.ready_start >=2:
            self.ready_start -= 1
            self.readyLabel.config(text=f"{self.ready_start}")
            self.my_window.after(1000, self.Hardupdate_readytime) # after 1 second , update
        # display start :)
        elif self.ready_start == 1:
            self.ready_start -= 1
            self.readyLabel.config(text="Start ! \n Good Luck :)")
            self.my_window.after(1000, self.start_hardQuiz)

    def start_hardQuiz(self):
        self.clearScreen()
    
        flashcard_data = get_flashcard_data()
        title, current_questions = flashcard_data[self.selected_flashcard_id]
        
        # Initialize quiz state
        self.current_question_index = 0
        self.score = 0
        self.total_questions = len(current_questions)
        self.current_questions = current_questions
        self.time_left = 30
        self.timer_id = None  # For tracking timer

        # Frame
        self.quiz_frame = Frame(self.my_window, bg="lightyellow", highlightthickness=1, highlightbackground="black")
        self.quiz_frame.pack(padx=20, pady=120)

        # Label
        self.progress_label = Label(self.quiz_frame,text=f"Question {self.current_question_index + 1}/{self.total_questions}",font=("Comic Sans Ms", 14, "bold"),bg="lightyellow")
        self.progress_label.pack(padx=20,pady=20)
        self.timer_label = Label(self.quiz_frame,text=f"Time Left: {self.time_left}s",font=("Comic Sans Ms", 15),bg="lightyellow",fg="red")                   
        self.timer_label.pack(padx=20,pady=5)
        self.question_label = Label(self.quiz_frame,wraplength=500,font=("Comic Sans Ms", 16),bg="lightyellow")                            
        self.question_label.pack(padx=20,pady=5)
        
        # Answer entry
        self.answer_entry = Entry(self.quiz_frame,font=("Comic Sans Ms", 14), width=35)          
        self.answer_entry.pack(pady=20,padx=15)

        # Submit & Next button
        self.submit_button = Button(self.my_window,text="Submit Answer",font=("Comic Sans Ms", 12),bg="salmon",command=self.check_hard_answer)                         
        self.submit_button.place(x="595", y="460")
        self.next_button = Button(self.my_window,text="Next Question",font=("Comic Sans Ms", 12), bg="salmon",command=self.next_hard_question,state=DISABLED)           
        self.next_button.place(x="815", y="460")
     
        self.show_hard_question()

    def show_hard_question(self):
        # if still got question in set
        if self.current_question_index >= len(self.current_questions):
            self.show_hard_final_score()
            return

        # reset timer
        self.cancel_timer()
        self.time_left = 30
        self.update_timer()

        term, definition = self.current_questions[self.current_question_index]
        self.correct_answer = definition

        # Update progress label
        self.progress_label.config(text=f"Question {self.current_question_index + 1}/{self.total_questions}")
        self.question_label.config(text=f"What is the definition of\n{term}")

        # Reset asnwer entry
        self.answer_entry.config(state=NORMAL)
        self.answer_entry.delete(0, END)
        self.answer_entry.focus()

        # Reset buttons
        self.submit_button.config(state=NORMAL)
        self.next_button.config(state=DISABLED)

    def cancel_timer(self):
        if self.timer_id is not None:
            self.my_window.after_cancel(self.timer_id)
            self.timer_id = None

    def update_timer(self):
        if self.time_left > 0:
            self.timer_label.config(text=f"Time Left: {self.time_left}s", font=("Comic Sans Ms",15))
            self.time_left -= 1
            self.timer_id = self.my_window.after(1000, self.update_timer)
        else:
            self.timer_label.config(text="Time's Up!")
            self.check_hard_answer()

    def check_hard_answer(self):
        # Cancel timer
        self.cancel_timer()
        
        self.answer_entry.config(state=DISABLED)
        self.submit_button.config(state=DISABLED)

        # Check answer
        user_answer = self.answer_entry.get().strip().lower()
        correct_answer = self.correct_answer.strip().lower()

        if user_answer == correct_answer:
            self.score += 1

        self.next_button.config(state=NORMAL)

    def next_hard_question(self):
        self.current_question_index += 1

        if self.current_question_index < self.total_questions:
            self.show_hard_question()
        else:
            self.show_hard_final_score()

    def show_hard_final_score(self):
        # Cancel any remaining timer
        self.cancel_timer()
        self.clearScreen()

        # Update progress for completed flashcard set
        update_progress(self.selected_flashcard_id)
        
        # Frame
        final_frame = Frame(self.my_window, bg="lightyellow" ,highlightthickness=2, highlightbackground="black")
        final_frame.pack(expand=True, anchor="center")
        
        # Label
        labelfinal1 = Label(final_frame, text="Quiz Complete !",font=("Comic Sans Ms", 24, "bold"),bg="lightyellow")
        labelfinal2 = Label(final_frame, text=f"Your final score : {self.score}/{self.total_questions}", font=("Comic Sans Ms",20),bg="lightyellow")
              
        # Grid
        labelfinal1.grid(row=0, column=0, sticky="n", pady=20, padx=20)
        labelfinal2.grid(row=1, column=0, sticky="n", padx=20)

        # Calculate percentage
        if self.total_questions > 0:
            percentage = (self.score / self.total_questions) * 100
        else:
            percentage = 0
            
        labelPercentage = Label(final_frame, text=f"Percentage: {percentage:.1f}%",font=("Comic Sans Ms", 20),bg="lightyellow")
        labelPercentage.grid(row=2, column=0, sticky="n", padx=20)
        buttonBack = Button(final_frame,text="Back to Main Menu",font=("Comic Sans Ms", 14),bg="salmon",command=self.Gomain_page)
        buttonBack.grid(row=3, column=0,sticky="n", pady=30)

    def tracking_progress(self, file_name="progress_tracking.txt"):
        self.clearScreen()
        progress = read_progress_file(file_name)

        # Get flashcard data id to title
        flashcard_data = get_flashcard_data()

        # Back button
        button_back = Button(self.my_window, text="\u2190", font=("Comic Sans Ms", 10), fg="black", bg="salmon", command=self.Gomain_page, width=5)
        button_back.place(x="20", y="18", anchor="nw")
        
        # Frame
        track_frame = Frame(self.my_window, bg="lightyellow")
        track_frame.pack( padx=20, pady=20)
        
        # Scroll Canvas
        self.canvas = Canvas(self.my_window, bg="lightyellow", highlightthickness=0)
        self.scrollbar = Scrollbar(self.my_window, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg="lightyellow")
        # Add frame to canvas
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        
        # Progress frame
        progress_frame = Frame(self.scrollable_frame, bg="lightyellow",highlightthickness=1, highlightbackground="black")
        progress_frame.pack(padx=610)

        # Label - Pack / Grid
        trackHeader = Label(track_frame, text="Tracking Progress", font=("Comic Sans Ms", 30, "bold"), bg="lightyellow")
        trackHeader.grid(row=0, column=0 ,pady=25, sticky="nw")

        if not progress:
            Label(self.scrollable_frame, text="No progress recorded yet!", font=("Comic Sans Ms", 16), bg="lightyellow").pack(pady=20)
        else:
            for flashcard_id, attempts in progress.items():
                # Get the title from flashcard_data, default to "Unknown" if not found
                flashcard_title = flashcard_data.get(flashcard_id, "Unknown")

                # Ensure flashcard_title is a string, in case it's returned as a list or tuple
                if isinstance(flashcard_title, (list, tuple)):
                    flashcard_title = flashcard_title[0]  # Get the first element if it's a list or tuple

                # Create a formatted string showing only the title and attempt count
                label_text = f"Flashcard Set : {flashcard_title} - {attempts} Times"
        
                # Display the result without extra symbols
                label_track_progress = Label(progress_frame, text=label_text, font=("Comic Sans Ms", 14), bg="lightyellow")
                label_track_progress.pack(pady=10, padx=20)



#######################################################################################################################################

