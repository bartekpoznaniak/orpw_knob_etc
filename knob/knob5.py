import tkinter as tk
import awesometkinter as atk
from awesometkinter import tooltip  # <--- TEJ LINII BRAKOWAŁO

root = tk.Tk()
root.title("Teensy Control Debug")

btn = tk.Button(root, text="Hello", command=root.destroy)
btn.pack(pady=10)

lbl = tk.Label(root, text='my label')
lbl.pack(pady=10)

# Teraz 'tooltip' jest już zdefiniowany dzięki importowi powyżej
btn.tp = tooltip(btn, "Hello world")
lbl.tp = tooltip(lbl, "Hello world")

# Możemy modyfikować właściwości przez referencję
btn.tp.waittime = 100
btn.tp.text = 'new text'

lbl.counter = 0

def foo():
    # Zmiana tooltipa co sekundę, aby symulować postęp
    lbl.counter = lbl.counter + 1 if lbl.counter < 100 else 0
    lbl.tp.update_tooltip('Progress: ' + str(lbl.counter) + '%') 
    root.after(1000, foo)

foo()

root.mainloop()

