from tkinter import *
import pygame

def Q20corp():

    pygame.mixer.init()
    def sound():
        pygame.mixer.music.load("sounds/correct.mp3")
        pygame.mixer.music.play(loops=0)


    def btn_clicked():
        print("Button Clicked")


    def sound():
        pygame.mixer.music.load("sounds/correct.mp3")
        pygame.mixer.music.play(loops=0)


    def next():
        window.destroy()
        import congrats
        congrats.congratsp()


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

    img0 = PhotoImage(file=f"Q20 Correct Images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=btn_clicked,
        relief="flat",
        background="#fff")

    # Delay the placement of b0 by 1700 milliseconds (1.7 seconds)
    window.after(700, lambda: b0.place(
        x=459, y=26,
        width=496,
        height=129))

    img1 = PhotoImage(file=f"Q20 Correct Images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=next,
        relief="flat",
        background="#fff")

    b1.place(
        x=1277, y=477,
        width=83,
        height=70)

    background_img = PhotoImage(file=f"Q20 Correct Images/background.png")
    background = canvas.create_image(
        706.5, 515.0,
        image=background_img)

    score_label = Label(window, text="+10", font=("Times new roman", 35,"bold"), fg="#052158",bg="#ffffff")
    score_label.place(x=1300, y=20)

    window.resizable(False, False)
    sound()
    window.mainloop()
