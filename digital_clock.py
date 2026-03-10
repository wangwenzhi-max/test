import tkinter as tk
import time
import pytz
from datetime import datetime

class DigitalClock:
    def __init__(self, master):
        self.master = master
        self.master.title('Digital Clock')
        self.timezones = ['UTC', 'America/New_York', 'Europe/London', 'Asia/Tokyo']
        self.labels = {}
        self.create_widgets()
        self.update_clock()

    def create_widgets(self):
        for tz in self.timezones:
            label = tk.Label(self.master, font=('calibri', 40), background='black', foreground='white')
            label.pack(anchor='center')
            self.labels[tz] = label

    def update_clock(self):
        for tz in self.timezones:
            timezone = pytz.timezone(tz)
            time_now = datetime.now(timezone).strftime('%Y-%m-%d %H:%M:%S')
            self.labels[tz].config(text=f'{tz}: {time_now}')
        self.master.after(1000, self.update_clock)

if __name__ == '__main__':
    root = tk.Tk()
    clock = DigitalClock(root)
    root.mainloop()