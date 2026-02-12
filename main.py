from tkinter import *
from tkinter import Button, ttk
import mysql.connector


def mainp():
    def btn_clicked():
        print("Button Clicked")

    def start():
        window.destroy()
        import login
        login.loginp()

    def lead():
        window.destroy()
        import leaderboard
        leaderboard.leaderboardp()

    def settings():
        window.destroy()
        import settings
        settings.setp()

    window = Tk()

    window.title("Pearl of the Orient Quest: Exploring Philippines Hidden Gems")
    window.iconbitmap(r'C:\Users\Edjennelle Adriano\PycharmProjects\pythonProject\images\logo.ico')
    window.geometry("1440x1024+248+8")
    window.configure(bg="#ffffff")
    canvas = Canvas(
        window,
        bg="#ffffff",
        height=1024,
        width=1440,
        bd=0,
        highlightthickness=0,
        relief="ridge")
    canvas.place(x=0, y=0)

    background_img = PhotoImage(file=f"main images/background.png")
    background = canvas.create_image(
        704.0, 512.0,
        image=background_img)

    img2 = PhotoImage(file=f"main images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=start,
        relief="flat")

    b2.place(
        x=500, y=572,
        width=464,
        height=154)

    img1 = PhotoImage(file=f"main images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=lead,
        relief="flat")

    b1.place(
        x=603, y=724,
        width=115,
        height=105)

    img0 = PhotoImage(file=f"main images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=settings,
        relief="flat")

    b0.place(
        x=738, y=724,
        width=115,
        height=105)

    window.resizable(False, False)
    window.mainloop()


mainp()
