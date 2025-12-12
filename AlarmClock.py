# import and global variables
import tkinter as tk
from datetime import datetime
from tkinter import messagebox



window = tk.Tk()
window.title("Alarm Clock ")
window.resizable(width=False, height=False)
window.geometry("500x300")
alarm_time  = None

# function for getting the current time
def get_current_time():
    current_time = datetime.now()
    time_label.config(text = current_time.strftime("%H:%M:%S"))
    compare_alarm_with_current_time(current_time)
    window.after(1000, get_current_time)


#function to set alarm timer
def set_alarm():
    global alarm_time
    current_time = datetime.now()
    alarm_time = current_time.replace(hour = int(hour_alarm_entry.get()) , minute = int(minute_alarm_entry.get()) , second = 0 , microsecond = 0 )
    latest_alarm_label.configure(text  = alarm_time.strftime("%H:%M:%S"))


# function for comparing time with alarm
def compare_alarm_with_current_time (current_time):
    global alarm_time
    if alarm_time is not None   and    alarm_time <= current_time:
        messagebox.showinfo("Showinfo", "You alarm happened")
        alarm_time = None
        latest_alarm_label.configure(text =" No alarm has been set  . . .")


# current time
time_label  = tk.Label(window , text = "00:00:00" , font  = ("Tahoma" , 28))
time_label.pack()

# text input hour
tk.Label(window , text = "Set Hour" , font  = ("Tahoma" , 15)).pack()
# input entry
hour_alarm_entry = tk.Entry(window)
hour_alarm_entry.pack()

# text input minute
tk.Label(window , text = "Set Minute" , font  = ("Tahoma" , 15)).pack()
# input entry
minute_alarm_entry = tk.Entry(window)
minute_alarm_entry.pack()

# button for set alarm
tk.Button(window , text = "Set Alarm" , command = set_alarm).pack()

# showing the last alarm
latest_alarm_label  = tk.Label(window , text = "No alarm has been set  . . .")
latest_alarm_label.pack()




# running application
get_current_time()
window.mainloop()