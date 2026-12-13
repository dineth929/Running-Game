import tkinter as tk
import random as ra
from PIL import Image,ImageTk
from tkinter import ttk as ttk
from src.paths import image_path

bg = tk.Tk()
bg2 = tk.Toplevel(bg)
bg.title("Snakes & Ladders")
bg.configure(bg="#1E293B")
bg2.configure(bg="#F8FAFC")
width1,height1 = 900,600
left1,right1=int(bg.winfo_screenwidth()/2-width1/2),int(bg.winfo_screenheight()/2-height1/2)
bg.geometry(f"{width1}x{height1}+{left1}+{right1}")
bg.resizable(False,False)
bg2.overrideredirect(True)

style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6)
style.configure("Game.TLabel", background="#1E293B", foreground="#F8FAFC")

img_board = Image.open(image_path("minigames", "snakes_ladders", "board.png"))
resize_board = img_board.resize((550,550))
photo_board = ImageTk.PhotoImage(resize_board)
label_board = tk.Label(bg, image=photo_board, bg="#F59E0B", bd=3, relief="solid")
label_board.image = photo_board
label_board.place(x=34, y=18)
img_ball_red,img_ball_blue = Image.open(image_path("minigames", "snakes_ladders", "red_mini_2.png")),Image.open(image_path("minigames", "snakes_ladders", "blue_mini_2.png"))
resize_ball_red,resize_ball_blue = img_ball_red.resize((40,40)),img_ball_blue.resize((40,40))
photo_ball_red,photo_ball_blue = ImageTk.PhotoImage(resize_ball_red),ImageTk.PhotoImage(resize_ball_blue)
label_ball_red,label_ball_blue = tk.Label(bg, image=photo_ball_red, bg="#1E293B", bd=0),tk.Label(bg, image=photo_ball_blue, bg="#1E293B", bd=0)
label_ball_red.image,label_ball_blue.image = photo_ball_red,photo_ball_blue
x1,y1,x2,y2,w1,w2=0,530,0,530,0,0
def start_bg():
    global name2,name1
    bg2.title("Names")
    width2,height2 = 600,400
    left2,right2=int(bg2.winfo_screenwidth()/2-width2/2),int(bg2.winfo_screenheight()/2-height2/2)
    bg2.geometry(f"{width2}x{height2}+{left2}+{right2}")
    bg2.resizable(False,False)
    satrt_image = Image.open(image_path("minigames", "snakes_ladders", "start_mini_2.png"))
    resize_Start = satrt_image.resize((300,300))
    photo_Start = ImageTk.PhotoImage(resize_Start)
    label_Start = tk.Label(bg2, image=photo_Start, bg="#F8FAFC", bd=0)
    label_Start.image = photo_Start
    label_Start.place(x=20 , y = 40)
    name_font = ("Segoe UI", 14, "bold")
    name1 = ttk.Entry(bg2, font=name_font)
    name1.place(x=430 , y=50, width=150, height=40)
    name2 = ttk.Entry(bg2, font=name_font)
    name2.place(x=430 , y=150, width=150, height=40)
    label1 = ttk.Label(bg2, background="#F8FAFC")
    label1.configure(text="Player 01\n  Name" , font=name_font, foreground="#1D4ED8")
    label1.place(x=320, y=50)
    label2 = ttk.Label(bg2, background="#F8FAFC")
    label2.configure(text="Player 02\n  Name" , font=name_font, foreground="#1D4ED8")
    label2.place(x=320, y=150)
    btn1_play = ttk.Button(bg2, text="Play", command=begin)
    btn1_play.place(x=340 , y=300, width=110, height=40)
    btn_exit = ttk.Button(bg2, text="Exit", command=quit_game)
    btn_exit.place(x=460 , y=300, width=110, height=40)
    bg.withdraw()
    bg2.mainloop()
def begin():
    global btn1,btn2
    btn1 = ttk.Button(bg, text=name1.get(), command=random1)
    btn2 = ttk.Button(bg, text=name2.get(), command=random2)
    btn1.place(x=615 , y=140, width=90, height=40)
    btn1.configure(state="disabled")
    btn2.place(x=765 , y=140, width=90, height=40)
    btn2.configure(state="disabled")
    bg2.withdraw()
    bg.deiconify()
def quit_game():
    bg.destroy()
def winner():
    global label1,label2,label_congr,btn_replay,btn1_exit
    btn1.configure(state="disabled")
    btn2.configure(state="disabled")
    congr = Image.open(image_path("minigames", "snakes_ladders", "congr.png"))
    resize_congr = congr.resize((300,70))
    photo_congr = ImageTk.PhotoImage(resize_congr)
    label_congr = tk.Label(bg, image=photo_congr, bg="#1E293B", bd=0)
    label_congr.image = photo_congr
    name_font = ("Segoe UI", 20 , "bold")
    label1 = ttk.Label(bg, style="Game.TLabel")
    label1.configure(text="Winner "+name1.get(), font=name_font, foreground="#FDE047")
    label2 = ttk.Label(bg, style="Game.TLabel")
    label2.configure(text="Winner "+name2.get(), font=name_font, foreground="#FDE047")
    if(w1==1):
        label1.place(x=650, y=420)
    if(w2==1):
        label2.place(x=650, y=420)
    label_congr.place(x=600 , y=330)
    btn_replay = ttk.Button(bg, text="Replay", command=replay)
    btn_replay.place(x=610 , y=520, width=120, height=40)
    btn1_exit = ttk.Button(bg, text="Exit", command=quit_game)
    btn1_exit.place(x=760 , y=520, width=120, height=40)
def replay():
    global x1,y1,x2,y2,w1,w2
    x1,y1,x2,y2,w1,w2=0,530,0,530,0,0
    label1.destroy()
    label2.destroy()
    label_congr.destroy()
    btn_replay.destroy()
    btn1_exit.destroy()
    start()
def random1():
    q1,q2,q3,q4,q5,q6,q7,q8,q9=2,2,2,2,2,2,2,2,2
    global x1,y1,w1
    n1 = ra.randint(1,6)
    p = str(n1)+".png"
    img_n1 = Image.open(image_path("minigames", "snakes_ladders", p))
    resize_n1 = img_n1.resize((100,100))
    photo_n1 = ImageTk.PhotoImage(resize_n1)
    label_n1 = tk.Label(bg, image=photo_n1, bg="#1E293B", bd=0)
    label_n1.image = photo_n1
    label_n1.place(x=615 , y=200)
    btn1.configure(state="disabled")
    btn2.configure(state="normal")
    if(y1==25): #line 10
        x1=x1-n1*54
        if(x1==8*54):
            x1,y1,q6=8*54,133,1
        if(x1==6*54):
            x1,y1,q6=6*54,133,1
        if(x1==3*54):
            x1,y1,q6=2*54,133,1
        if(x1<=54):
            x1,y1,w1=54,25,1
            winner()
    if(y1==80): #line 09
        x1=x1+n1*54
        if(x1==7*54):
            x1,y1,q5=4*54,414,1
        if(x1>10*54):
            label_ball_red.place(x=10*54 , y=75)
            label_ball_red.place(x=10*54 , y=25)
            x1,y1=11*54-(x1-10*54),25
            if(x1==8*54):
                x1,y1,q6=8*54,133,1
            if(x1==6*54):
                x1,y1,q6=6*54,133,1
    if(y1==133 and q6!=1): #line 08
        x1=x1-n1*54
        if(x1==10*54):
            x1,y1=10*54,25
        if(x1==54):
            x1,y1=54,25
        if(x1<54):
            label_ball_red.place(x=54 , y=133)
            label_ball_red.place(x=54 , y=80)
            x1,y1=54-x1,80
    if(y1==191): #line 07
        x1=x1+n1*54
        if(x1==2*54):
            x1,y1,q3=2*54,472,1
        if(x1==4*54):
            x1,y1,q4=54,249,1
        if(x1>10*54):
            label_ball_red.place(x=10*54 , y=191)
            label_ball_red.place(x=10*54 , y=133)
            x1,y1=11*54-(x1-10*54),133
            if(x1==10*54):
                x1,y1=10*54,25
    if(y1==249 and q4!=1): #line 06
        x1=x1-n1*54
        if(x1==10*54):
            x1,y1,q9=7*54,191,1
        if(x1==7*54 and q9!=1):
            x1,y1,q2=7*54,365,1
        if(x1<54):
            label_ball_red.place(x=54 , y=249)
            label_ball_red.place(x=54 , y=191)
            x1,y1=54-x1,191
            if(x1==2*54):
                x1,y1,q3=2*54,472,1
            if(x1==4*54):
                x1,y1,q4=54,249,1
    if(y1==307): #line 05
        x1=x1+n1*54
        if(x1>10*54):
            label_ball_red.place(x=10*54 , y=307)
            label_ball_red.place(x=10*54 , y=249)
            x1,y1=11*54-(x1-10*54),249
            if(x1==10*54):
                x1,y1,q9=7*54,191,1
            if(x1==7*54 and q9!=1):
                x1,y1,q2=7*54,365,1
    if(y1==365 and q2==2): #line 04
        x1=x1-n1*54
        if(x1<54):
            label_ball_red.place(x=54 , y=365)
            label_ball_red.place(x=54 , y=307)
            x1,y1=54-x1,307
    if(y1==414 and q5!=1): #line 03
        x1=x1+n1*54
        if(x1==54):
            x1,y1=2*54,307
        if(x1==8*54):
            x1,y1=4*54,80
        if(x1>10*54):
            label_ball_red.place(x=10*54 , y=414)
            label_ball_red.place(x=10*54 , y=365)
            x1,y1=11*54-(x1-10*54),365
    if(y1==472 and  q3!=1): #line 02
        x1=x1-n1*54
        if(x1==4*54):
            x1,y1,q1=7*54,530,1
        if(x1<54):
            label_ball_red.place(x=54 , y=472)
            label_ball_red.place(x=54 , y=414)
            x1,y1=54-x1,414
            if(x1==54):
                x1,y1=2*54,307
    if(y1==530 and q1!=1): #line 01
        x1=x1+n1*54
        if(x1==4*54):
            x1,y1=7*54,472
        if(x1==54):
            x1,y1=3*54,365
        if(x1==9*54):
            x1,y1=10*54,365
        if(x1>10*54):
            label_ball_red.place(x=10*54 , y=530)
            label_ball_red.place(x=10*54 , y=472)
            x1,y1=11*54-(x1-10*54),472
    label_ball_red.place(x=x1 , y=y1)
def random2():
    q1,q2,q3,q4,q5,q6,q7,q8,q9=2,2,2,2,2,2,2,2,2
    global x2,y2,w2
    n2 = ra.randint(1,6)
    p = str(n2)+".png"
    img_n2 = Image.open(image_path("minigames", "snakes_ladders", p))
    resize_n2 = img_n2.resize((100,100))
    photo_n2 = ImageTk.PhotoImage(resize_n2)
    label_n2 = tk.Label(bg, image=photo_n2, bg="#1E293B", bd=0)
    label_n2.image = photo_n2
    label_n2.place(x=750 , y=200)
    btn1.configure(state="normal")
    btn2.configure(state="disabled")
    if(y2==25): #line 10
        x2=x2-n2*54
        if(x2==8*54):
            x2,y2,q6=8*54,133,1
        if(x2==6*54):
            x2,y2,q6=6*54,133,1
        if(x2==3*54):
            x2,y2,q6=2*54,133,1
        if(x2<=54):
            x2,y2,w2=54,25,1
            winner()
    if(y2==80): #line 09
        x2=x2+n2*54
        if(x2==7*54):
            x2,y2,q5=4*54,414,1
        if(x2>10*54):
            label_ball_blue.place(x=10*54 , y=75)
            label_ball_blue.place(x=10*54 , y=25)
            x2,y2=11*54-(x2-10*54),25
            if(x2==8*54):
                x2,y2,q6=8*54,133,1
            if(x2==6*54):
                x2,y2,q6=6*54,133,1
    if(y2==133 and q6!=1): #line 08
        x2=x2-n2*54
        if(x2==10*54):
            x2,y2=10*54,25
        if(x2==54):
            x2,y2=54,25
        if(x2<54):
            label_ball_blue.place(x=54 , y=133)
            label_ball_blue.place(x=54 , y=80)
            x2,y2=54-x2,80
    if(y2==191): #line 07
        x2=x2+n2*54
        if(x2==2*54):
            x2,y2,q3=2*54,472,1
        if(x2==4*54):
            x2,y2,q4=54,249,1
        if(x2>10*54):
            label_ball_blue.place(x=10*54 , y=191)
            label_ball_blue.place(x=10*54 , y=133)
            x2,y2=11*54-(x2-10*54),133
            if(x2==10*54):
                x2,y2=10*54,25
    if(y2==249 and q4!=1): #line 06
        x2=x2-n2*54
        if(x2==10*54):
            x2,y2,q9=7*54,191,1
        if(x2==7*54 and q9!=1):
            x2,y2,q2=7*54,365,1
        if(x2<54):
            label_ball_blue.place(x=54 , y=249)
            label_ball_blue.place(x=54 , y=191)
            x2,y2=54-x2,191
            if(x2==2*54):
                x2,y2,q3=2*54,472,1
            if(x2==4*54):
                x2,y2,q4=54,249,1
    if(y2==307): #line 05
        x2=x2+n2*54
        if(x2>10*54):
            label_ball_blue.place(x=10*54 , y=307)
            label_ball_blue.place(x=10*54 , y=249)
            x2,y2=11*54-(x2-10*54),249
            if(x2==10*54):
                x2,y2,q9=7*54,191,1
            if(x2==7*54 and q9!=1):
                x2,y2,q2=7*54,365,1
    if(y2==365 and q2==2): #line 04
        x2=x2-n2*54
        if(x2<54):
            label_ball_blue.place(x=54 , y=365)
            label_ball_blue.place(x=54 , y=307)
            x2,y2=54-x2,307
    if(y2==414 and q5!=1): #line 03
        x2=x2+n2*54
        if(x2==54):
            x2,y2=2*54,307
        if(x2==8*54):
            x2,y2=4*54,80
        if(x2>10*54):
            label_ball_blue.place(x=10*54 , y=414)
            label_ball_blue.place(x=10*54 , y=365)
            x2,y2=11*54-(x2-10*54),365
    if(y2==472 and  q3!=1): #line 02
        x2=x2-n2*54
        if(x2==4*54):
            x2,y2,q1=7*54,530,1
        if(x2<54):
            label_ball_blue.place(x=54 , y=472)
            label_ball_blue.place(x=54 , y=414)
            x2,y2=54-x2,414
            if(x2==54):
                x2,y2=2*54,307
    if(y2==530 and q1!=1): #line 01
        x2=x2+n2*54
        if(x2==4*54):
            x2,y2=7*54,472
        if(x2==54):
            x2,y2=3*54,365
        if(x2==9*54):
            x2,y2=10*54,365
        if(x2>10*54):
            label_ball_blue.place(x=10*54 , y=530)
            label_ball_blue.place(x=10*54 , y=472)
            x2,y2=11*54-(x2-10*54),472
    label_ball_blue.place(x=x2 , y=y2)
def start():
    btn1.configure(state="normal")
    btn3.configure(state="disabled")
    label_ball_red.place(x=650 , y=338);label_ball_blue.place(x=785 , y=338)
btn3 = ttk.Button(bg, text="Start Game", command=start)
btn3.place(x=600 , y=50, width=280, height=50)
start_bg()
