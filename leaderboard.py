from tkinter import *
from tkinter import Button, ttk
import mysql.connector

def leaderboardp():

    def btn_clicked():
        print("Button Clicked")


    def back():
        window.destroy()
        import main
        main.mainp()

    def lhard():
        window.destroy()
        import leadhard
        leadhard.leadhardp()

    def leasy():
        window.destroy()
        import Leadeasy
        Leadeasy.leadeasyp()

    def lmedium():
        window.destroy()
        import leadmedium
        leadmedium.leadmediump()

    def loverall():
        window.destroy()
        import leadoverall
        leadoverall.leadoverallp()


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

    background_img = PhotoImage(file=f"Leaderboard images/background.png")
    background = canvas.create_image(
        720.0, 512.0,
        image=background_img)

    img0 = PhotoImage(file=f"Leaderboard images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat",
        background="#7DC2F4")

    b0.place(
        x=24, y=18,
        width=83,
        height=70)

    img1 = PhotoImage(file=f"Leaderboard images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=lhard,
        relief="flat",
        background="#7DC2F4")

    b1.place(
        x=480, y=660,
        width=500,
        height=125)

    img2 = PhotoImage(file=f"Leaderboard images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=loverall,
        relief="flat",
        background="#7DC2F4")

    b2.place(
        x=480, y=810,
        width=500,
        height=125)

    img3 = PhotoImage(file=f"Leaderboard images/img3.png")
    b3 = Button(
        image=img3,
        borderwidth=0,
        highlightthickness=0,
        command=leasy,
        relief="flat",
        background="#7DC2F4")

    b3.place(
        x=480, y=360,
        width=500,
        height=125)

    img4 = PhotoImage(file=f"Leaderboard images/img4.png")
    b4 = Button(
        image=img4,
        borderwidth=0,
        highlightthickness=0,
        command=lmedium,
        relief="flat",
        background="#7DC2F4")

    b4.place(
        x=480, y=510,
        width=500,
        height=125)



    window.resizable(False, False)
    window.mainloop()
