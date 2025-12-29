import tkinter as tk
from tkdial import Dial

def update_label(value):
    # Funkcja wywoływana przy każdym ruchu pokrętła
    label.config(text=f"Głośność: {value}%")
    
    # Opcjonalnie: zmiana koloru tekstu, gdy jest za głośno
    if value > 80:
        label.config(fg="red")
    else:
        label.config(fg="black")

# 1. Tworzenie głównego okna
root = tk.Tk()
root.title("Przykład Knob Python 2025")
root.geometry("300x400")

# 2. Tworzenie pokrętła (Dial)
# Parametry:
# - start: wartość początkowa
# - end: wartość końcowa
# - integer: True (tylko liczby całkowite)
# - color_gradient: kolory przejścia pokrętła
knob = Dial(root, 
            start=0, 
            end=100, 
            integer=True, 
            radius=100, 
            unit_length=10, 
            unit_width=5,
            color_gradient=("green", "red"),
            command=lambda: update_label(knob.get()))

knob.pack(pady=40)

# 3. Etykieta wyświetlająca wartość
label = tk.Label(root, text="Głośność: 0%", font=("Arial", 16))
label.pack(pady=20)

# Uruchomienie aplikacji
root.mainloop()

