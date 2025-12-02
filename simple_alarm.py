from tkinter import *                                       # imoprt all function from tkinter
from tkinter import simpledialog, messagebox, Scrollbar     # import specific function from tkinter
from datetime import datetime, timedelta                    # import specific function from datetime
from threading import Thread                                # import specific function from thread
import re                                                   
import time
import winsound

class Alarm:
    def __init__(self, root):
        self.root = root
        root.title("ALARM CLOCK")   # window title
        root.geometry("550x750")    # set window size
        root.config(bg="salmon")    # window background color

        # center the window
        app_width=550
        app_height=750

        screen_width=root.winfo_screenwidth()       # use for check the screen width -> different computer differ screen size (1536px-> my computer one)
        screen_height=root.winfo_screenheight()     # same as above but this one is height (864px-> my computer one)
        
        x = (screen_width/2)-(app_width/2)          #493
        y = (screen_height/2)-(app_height/2)        #57        format to calculate the screen center position for x and y
        
        root.geometry(f'{app_width}x{app_height}+{int(x)}+{int(y-35)}')     # y-35 to prevent the window covered by the taskbar

        self.alarms = []                            # create a list to save the alarms 

        self.snooze_duration = 5  # Default snooze duration
        
        # Creae a line by using frame to seperate the menu
        timeframe = Frame(root, bg="black",height=2)  
        timeframe.pack(fill='x')

        # Header label
        header = Label(root, text="A L A R M  C L O C K", font=('Helvetica', 18, 'bold'), bg="salmon", fg="white")
        header.pack(pady=15)

        # Frame for time-related elements
        timeframe = Frame(root, bg="light salmon")  
        timeframe.pack(fill='x', pady=20)           # fill='x' to fill the frame to whole x axis (row)

        # Time label
        time_label = Label(timeframe, text="--- T I M E ---", font=('Helvetica', 18, 'bold'), bg="light salmon", fg='white')
        time_label.pack(pady=10)

        # Current time display
        self.current_time_label = Label(timeframe, font=('Helvetica', 18, 'bold'), bg="light salmon", fg='white')
        self.current_time_label.pack(pady=10)

        # Start updating the time
        self.update_time()                          # update the current time to current_time_label

        timeframe.pack(fill='x', pady=20)           # fill='x' to fill the frame to whole x axis (row)

        # Frame for alarm list
        self.alarm_list_frame = Frame(root, bg="white")
        self.alarm_list_frame.pack(padx=20, expand=True, fill=BOTH) # expand controls whether the widget gets extra space at all. 

        # Scrollbar for the Listbox (To show where you click) --> foreground is the font color when selected
        scrollbar = Scrollbar(self.alarm_list_frame)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Scrollable Alarm List
        self.alarm_listbox = Listbox(self.alarm_list_frame, font=("Helvetica", 20), bg="white", selectbackground="orange", selectforeground="black", yscrollcommand=scrollbar.set)
        self.alarm_listbox.pack(side=LEFT, expand=True, fill=BOTH, pady=5)
       
        # Dragging the scrollbar scrolls the Listbox content.
        # Using the mouse wheel or keyboard shortcuts (e.g., arrow keys) to scroll the Listbox also updates the scrollbar position.
        scrollbar.config(command=self.alarm_listbox.yview)

        # Add Alarm button
        add_button = Button(root, text="+ ADD ALARM", command=self.add_alarm, font=('Helvetica', 10), bg="mistyrose", width=30, height=1)
        add_button.pack(pady=5)

        # Delete Alarm button
        delete_button = Button(root, text="🗑 DELETE SELECTED ALARM", command=self.delete_alarm, font=('Helvetica', 10), bg="mistyrose", width=30, height=1)
        delete_button.pack(pady=5)

        # Edit Alarm button
        edit_button = Button(root, text="📝 EDIT SELECTED ALARM", command=self.edit_alarm, font=('Helvetica', 10), bg="mistyrose", width=30, height=1)
        edit_button.pack(pady=5)
        
        # Creates menu
        menu_bar = Menu(self.root)              
        settings_menu = Menu(menu_bar, tearoff=0)                                                                   # creates a submenu
        settings_menu.add_command(label="Customize Snooze Duration", command=self.customize_snooze)
        settings_menu.add_command(label="Customize Alarm Sound", command=self.customize_radiobutton)
        menu_bar.add_cascade(label="Settings", menu=settings_menu)                                                  # adds the settings_menu as a cascading submenu to the menu_bar under the label "Settings".
        self.root.config(menu=menu_bar)                                                                             # attaches the menu_bar to the main application window
        
        self.selected_alarm = StringVar(value="Classic Alarm")  # Default ringtone = classic alarm

    def update_time(self):
        # Get current time and format it
        current_time = datetime.now().strftime("%I:%M %p")      # Time format = HH/MM PM/AM (12-hour clock)
        current_time = re.sub(r'^0', '', current_time)          # strip the extra 0 like 09:09 AM --> 9:09 AM
        
        # Update the label
        self.current_time_label.config(text=current_time)
        
        # Call this method again after 1000 ms (1 second)
        self.current_time_label.after(1000, self.update_time)

    def add_alarm(self):
        # Input validation
        time_format = r'^(0?[1-9]|1[0-2]):[0-5][0-9] \s*[APap][Mm]$'        # 0?[1-9]: Matches single-digit hours, optionally prefixed by 0 (e.g., 1, 9, 01, 09), 1[0-2]: Matches hours 10, 11, and 12.
                                                                            # \s* allows flexibility in spacing
        
        # Ask user for alarm input (displays a dialog box prompting the user to input a string.)
        time_str = simpledialog.askstring("➕ Add Alarm", "Enter alarm time (HH:MM AM/PM):", parent=self.root)

        if time_str:
            # Normalize input: remove extra spaces
            # for eg:   09:09   AM, the extra spaces will be stripped
            time_str = re.sub(r'\s+', ' ', time_str.strip())
            
            # Validation, if input not match with format, showerror
            if not re.match(time_format, time_str):
                messagebox.showerror("Invalid time", "Please enter time in HH:MM AM/PM format.\nEg: 06:06 pm | 9:09 AM | 12:35 aM")
            
            else:
                # change the forat into (HH:MM)one space(AM/PM)-->just capital letter can shown
                time_str = datetime.strptime(time_str, "%I:%M %p").strftime("%I:%M %p").upper()

                time_str = re.sub(r'^0', '', time_str)  # Remove leading 0
                
                # Check if the alarm time already exists in the list (prevent two same time alarm is set)
                if time_str in self.alarms:
                    messagebox.showwarning("Duplicate Alarm", "This alarm time already exists. Please choose a different time.")
                else:

                    # Add the alarm that set into the list box by append function
                    # Save into 'alarms' list
                    self.alarms.append(time_str)
                
                    # Add the alarm into listbox to show it
                    # END is used to append the item at the last position of the list.
                    self.alarm_listbox.insert(END, time_str)
                
        print(self.alarms)        # easy to see the current list   

    def delete_alarm(self):
        # Get the selected alarm index
        selected_index = self.alarm_listbox.curselection()

        match selected_index:
            case []:  # No selection
                messagebox.showwarning("No Selection", "Please select an alarm to delete!")

            case _:  # An item is selected
                # Confirm deletion
                response = messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this alarm?")
                if response:  # If the user confirms
                    self.alarm_listbox.delete(selected_index)
                    del self.alarms[selected_index[0]]

                    # Feedback for successful deletion (optional)
                    messagebox.showinfo("Deleted", "The selected alarm has been deleted.")

        print(self.alarms)  # Print updated alarm list for debugging


    def edit_alarm(self):
        selected_index = self.alarm_listbox.curselection()
        if not selected_index:
            messagebox.showwarning("No Selection", "Please select an alarm to edit!")
            return

        current_alarm = self.alarms[selected_index[0]]
        new_time_str = simpledialog.askstring("Edit Alarm", f"Current alarm time is '{current_alarm}'. Enter new alarm time (HH:MM AM/PM):", parent=self.root)

        if new_time_str:
            # Normalize input: remove extra spaces
            new_time_str = re.sub(r'\s+', ' ', new_time_str.strip())
            
            # Validate the new time format
            if re.match(r'^(0?[1-9]|1[0-2]):[0-5][0-9] \s*[APap][Mm]$', new_time_str):
                 # change the forat into (HH:MM)one space(AM/PM)-->just capital letter can shown
                new_time_str = datetime.strptime(new_time_str, "%I:%M %p").strftime("%I:%M %p").upper()
                
                new_time_str = re.sub(r'^0', '', new_time_str)  # Remove leading 0
                
                # Update the alarm in the list and listbox
                self.alarms[selected_index[0]] = new_time_str
                self.alarm_listbox.delete(selected_index)
                self.alarm_listbox.insert(selected_index, new_time_str)
            else:
                messagebox.showerror("Invalid time", "Please enter time in HH:MM AM/PM format.\nEg: 06:06 PM | 9:09 AM | 12:35 PM")
        
        print(self.alarms)        # easy to see the current list   

    def play_alarm_sound(self, alarm_time): 
        def sound_thread():
            self.playing_alarm = True  # Start the alarm
            selected_sound = self.selected_alarm.get() if self.selected_alarm else "Classic Alarm" #if no alarm selected, set classic alarm as default
            sound_function = {
                "Classic Alarm": play_classic_alarm,
                "Siren Alarm": play_siren_alarm,
                "Heartbeat Alarm": play_heartbeat_alarm,
                "Pulsing Alarm": play_pulsing_alarm,
                "Rising Alarm": play_rising_alarm,
                "Double Tone Alarm": play_double_tone_alarm,
                "Chime Alarm": play_chime_alarm,
                "Vibration Alarm": play_vibration_alarm,
            }.get(selected_sound, play_classic_alarm)

            #play the selected sound
            sound_function(self)
            self.playing_alarm = False  # Reset the flag after playing
            
            time.sleep(1.0)
            
        # Start the sound in a separate thread
        # daemn true to ensures that the thread ends when the main program exits.
        Thread(target=sound_thread, daemon=True).start()

        response = messagebox.askyesno("⏰ ALARM", f"It's {alarm_time}!\nDo you want to snooze the alarm?")
       
        if response:
            
            snoozed_time = (datetime.strptime(alarm_time, "%I:%M %p") + timedelta(minutes=self.snooze_duration)).strftime("%I:%M %p")

            if alarm_time in self.alarms:
               
                # change the format into (HH:MM)one space(AM/PM)-->just capital letter can shown
                snoozed_time = datetime.strptime(snoozed_time, "%I:%M %p").strftime("%I:%M %p").upper()
                
                snoozed_time = re.sub(r'^0', '', snoozed_time)  # Remove leading 0
                
                self.alarms[self.alarms.index(alarm_time)] = snoozed_time

                self.playing_alarm = False  # Reset the flag after playing
            self.update_listbox()

            messagebox.showinfo("Snooze", f"The alarm has been snoozed for {self.snooze_duration} minutes.")
        
        else:
            if alarm_time in self.alarms:
                self.alarms.remove(alarm_time)
                
                self.playing_alarm = False  # Reset the flag after playing
            self.update_listbox()
            
    def customize_radiobutton(self):
        # new window
        self.customizewindow = Toplevel(self.root)
        self.customizewindow.title("Customize alarm")
        self.customizewindow.geometry("300x400")
        self.customizewindow.configure(bg="light salmon")
        
        # let the sub window just can open once
        self.customizewindow.transient(self.root)  
        self.customizewindow.grab_set()
        
        alarm_functions = {
            "Classic Alarm": play_classic_alarm,
            "Siren Alarm": play_siren_alarm,
            "Heartbeat Alarm": play_heartbeat_alarm,
            "Pulsing Alarm": play_pulsing_alarm,
            "Rising Alarm": play_rising_alarm,
            "Double Tone Alarm": play_double_tone_alarm,
            "Chime Alarm": play_chime_alarm,
            "Vibration Alarm": play_vibration_alarm,
        }
       
        frame1 = Frame(self.customizewindow, bg="orangered")
        frame1.pack(fill='x', pady=20)

        # Title prompt inside the frame
        prompt_select = Label(frame1, text="Select an Alarm Sound:", font=("Helvetica", 18, 'bold'), bg='orangered', fg='white')
        prompt_select.pack(pady=10)

        self.alarm_time = StringVar()
        self.selected_alarm = StringVar(value="Classic Alarm")  # Default ringtone
        self.running_alarm = False
        

        # Radiobuttons for each alarm
        for alarm_name in alarm_functions.keys():
            choose_alarmButton = Radiobutton(self.customizewindow, text=alarm_name, variable=self.selected_alarm, value=alarm_name, font=("Helvetica", 14, 'bold'), bg='light salmon', fg='black')
            choose_alarmButton.pack(anchor='w', padx=20)
            
    def customize_snooze(self):
        new_duration = simpledialog.askinteger(
            "Snooze Duration",
            "Enter snooze duration in minutes (1-60):",
            parent=self.root,
            minvalue=1,
            maxvalue=60
        )
        if new_duration:
            self.snooze_duration = new_duration
            messagebox.showinfo("Snooze Updated", f"Snooze duration set to {new_duration} minutes.")

        
    def update_listbox(self):
        self.alarm_listbox.delete(0, END)
        for alarm in self.alarms:
            self.alarm_listbox.insert(END, alarm)

# Define all alarm tones
def play_classic_alarm(self):
    alarm_pattern = [
        (1000, 500), (1000, 500), (1000, 500), (1000, 500),
        (1200, 500), (1200, 500), (1200, 500), (1200, 500),
        (1500, 500), (1500, 500), (1500, 500), (1500, 500)
    ]
    for _ in range(3):
        for freq, duration in alarm_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def play_siren_alarm(self):
    siren_pattern = [
        (500, 500), (800, 500), (500, 500), (800, 500),
        (400, 500), (1000, 500), (400, 500), (1000, 500)
    ]
    for _ in range(4):
        for freq, duration in siren_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def play_heartbeat_alarm(self):
    heartbeat_pattern = [
        (400, 600), (400, 600), (400, 600), (400, 600),
        (600, 600), (600, 600), (600, 600), (600, 600)
    ]
    for _ in range(2):
        for freq, duration in heartbeat_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def play_pulsing_alarm(self):
    pulsing_pattern = [
        (400, 400), (600, 400), (800, 400), (1000, 400),
        (1200, 400), (1400, 400), (1600, 400), (1800, 400)
    ]
    for _ in range(2):
        for freq, duration in pulsing_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def play_rising_alarm(self):
    rising_pattern = [
        (400, 500), (500, 500), (600, 500), (700, 500),
        (800, 500), (900, 500), (1000, 500), (1200, 500)
    ]
    for freq, duration in rising_pattern:
        if not self.playing_alarm:  # Stop if the flag is set to False
                return
        winsound.Beep(freq, duration)

def play_double_tone_alarm(self):
    double_tone_pattern = [
        (800, 300), (1200, 300), (800, 300), (1200, 300),
        (800, 300), (1200, 300), (800, 300), (1200, 300)
    ]
    for _ in range(3):
        for freq, duration in double_tone_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def play_chime_alarm(self):
    chime_pattern = [
        (600, 300), (800, 300), (1000, 300), (800, 300),
        (600, 300), (800, 300), (1000, 300), (800, 300)
    ]
    for _ in range(2):
        for freq, duration in chime_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def play_vibration_alarm(self):
    vibration_pattern = [
        (400, 200), (600, 200), (400, 200), (600, 200),
        (400, 200), (600, 200), (400, 200), (600, 200)
    ]
    for _ in range(3):
        for freq, duration in vibration_pattern:
            if not self.playing_alarm:  # Stop if the flag is set to False
                return
            winsound.Beep(freq, duration)

def detect_alarms(alarmz):
    while True:
        curr_dt = datetime.now().strftime("%I:%M %p") #format curr datetime
        curr_dt = re.sub(r'^0', '', curr_dt)
        if curr_dt in alarmz.alarms:
            alarmz.play_alarm_sound(curr_dt)
        time.sleep(1.0)

def main():
    try:
        root = Tk()
        root.resizable(False, False)
        alarmApp = Alarm(root)
        Thread(target=detect_alarms, args=(alarmApp,)).start()
        root.mainloop()
    except Exception:
        print(f"Unexpected error in main: {Exception}")

main()
