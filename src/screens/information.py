import tkinter as tk
from tkinter import ttk
from PIL import Image,ImageTk
from src.paths import image_path

def close(event=None):
   screen.destroy()
def loop():
   global screen
   screen = tk.Tk()
   screen.overrideredirect(True)
   width_intro,height_intro = 420,520
   left_intro,right_intro = int(screen.winfo_screenwidth()/2-width_intro/2),int(screen.winfo_screenheight()/2-height_intro/2)
   screen.geometry(f"{width_intro}x{height_intro}+{left_intro}+{right_intro}")
   img_intro = Image.open(image_path("backgrounds", "information_background.png"))
   resize_intro = img_intro.resize((width_intro,height_intro))
   photo_intro = ImageTk.PhotoImage(resize_intro)
   label_intro = tk.Label(screen, image=photo_intro, bd=0)
   label_intro.image = photo_intro
   label_intro.pack()

   style = ttk.Style()
   style.configure("Custom.TLabel" , background="#7B3414", foreground="white")
   style.configure("Title.TLabel", background="#7B3414", foreground="#FDE68A")

   title_lbl = ttk.Label(screen, text="HOW TO PLAY", font=("Segoe UI", 22, "bold"), style="Title.TLabel")
   title_lbl.place(relx=0.5, y=42, anchor="center")

   controls_lbl = ttk.Label(
       screen,
       text="\u2022  Press SPACE to Jump over fires\n\u2022  Click Pause anytime during a run",
       font=("Segoe UI", 14, "bold"),
       style="Custom.TLabel",
       justify="left",
   )
   controls_lbl.place(x=32, y=110)

   details = ttk.Label(
       screen,
       text="Choose between Cat and Dog runners.\nExplore 5 progressive levels and unlock\n5 scenic backgrounds using your coins!",
       font=("Segoe UI", 12),
       style="Custom.TLabel",
       justify="left",
   )
   details.place(x=32, y=260)

   button = Image.open(image_path("ui", "done.png"))
   resize_button = button.resize((130,64))
   photo_button = ImageTk.PhotoImage(resize_button)
   label_button = ttk.Label(screen, image=photo_button, style="Custom.TLabel", cursor="hand2")
   label_button.image = photo_button
   label_button.place(relx=0.5, y=440, anchor="center")
   label_button.bind("<Button-1>" , close)
   screen.mainloop()
