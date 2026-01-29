import tkinter as tk
from tkinter import Label, Button, Text, OptionMenu
import pyttsx3
from PIL import Image, ImageTk

def speak_text():
    text = text_box.get("1.0", "end").strip()
    if text == "":
        return

    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    gender = gender_var.get()
    engine.setProperty('voice', voices[0].id if gender == "Male" else voices[1].id)

    speed_value = speed_var.get().split()[0]
    rate = int(200 * float(speed_value))
    engine.setProperty('rate', rate)

    engine.say(text)
    engine.runAndWait()
    engine.stop()

def clear_text():
    text_box.delete("1.0", "end")

def download_audio():
    text = text_box.get("1.0", "end").strip()
    if text == "":
        return

    engine = pyttsx3.init()
    engine.save_to_file(text, "output.mp3")
    engine.runAndWait()
    engine.stop()

def exit_app():
    w.destroy()


w = tk.Tk()
w.title("Text To Speech Application")
w.geometry("1000x600")

# ---------------- Background Image ----------------
bg_image = Image.open("background.jpg")
bg_image = bg_image.resize((1000, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(w, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ---------------- Title ----------------
title = Label(w, text="Text To Speech Application",
              font=("Verdana", 22, "bold"),
              bg="white")
title.place(relx=0.5, y=50, anchor="center")

# ---------------- Main Container ----------------
container = tk.Frame(w)
container.place(relx=0.5, rely=0.5, anchor="center")

container.columnconfigure(0, weight=1)
container.columnconfigure(1, weight=1)

# ---------------- LEFT SIDE (Textbox only white) ----------------
text_box = Text(container, height=18, width=45,
                wrap="word", font=("Arial", 12),
                bg="white", bd=2, relief="solid")
text_box.grid(row=0, column=0, padx=60, pady=20)

# ---------------- RIGHT SIDE ----------------
right_frame = tk.Frame(container)
right_frame.grid(row=0, column=1, padx=60, pady=20, sticky="n")

Label(right_frame, text="Select Gender",
      font=("Arial", 12, "bold")).pack(anchor="w", pady=5)

gender_list = ["Male", "Female"]
gender_var = tk.StringVar(value="Male")
gender_menu = OptionMenu(right_frame, gender_var, *gender_list)
gender_menu.config(width=10)
gender_menu.pack(pady=5)

Label(right_frame, text="Select Speed",
      font=("Arial", 12, "bold")).pack(anchor="w", pady=5)

speed_list = ["0.5 x", "1 x", "1.5 x", "2 x", "2.5 x"]
speed_var = tk.StringVar(value="1 x")
speed_menu = OptionMenu(right_frame, speed_var, *speed_list)
speed_menu.config(width=10)
speed_menu.pack(pady=5)

# ---------------- Buttons (2x2) ----------------
btn_frame = tk.Frame(right_frame)
btn_frame.pack(pady=20)

Button(btn_frame, text="Start", width=12,
       bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
       command=speak_text).grid(row=0, column=0, padx=10, pady=10)

Button(btn_frame, text="Download", width=12,
       bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
       command=download_audio).grid(row=0, column=1, padx=10, pady=10)

Button(btn_frame, text="Clear", width=12,
       bg="#FFC107", fg="black", font=("Arial", 10, "bold"),
       command=clear_text).grid(row=1, column=0, padx=10, pady=10)

Button(btn_frame, text="Exit", width=12,
       bg="#F44336", fg="white", font=("Arial", 10, "bold"),
       command=exit_app).grid(row=1, column=1, padx=10, pady=10)

w.mainloop()
