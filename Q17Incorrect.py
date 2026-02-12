from tkinter import *
import pygame

def Q17incop():

    pygame.mixer.init()


    def sound():
        pygame.mixer.init()
        pygame.mixer.music.load("sounds/wrong.mp3")
        pygame.mixer.music.play(loops=0)


    def btn_clicked():
        print("Button Clicked")


    def next():
        window.destroy()
        import Q18
        Q18.Q18p()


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

    img0 = PhotoImage(file=f"Q17 Incorrect Images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=next,
        relief="flat",
        background="#fff")

    b0.place(
        x=1277, y=477,
        width=83,
        height=70)

    background_img = PhotoImage(file=f"Q17 Incorrect Images/background.png")
    background = canvas.create_image(
        736.5, 513.5,
        image=background_img)

    img1 = PhotoImage(file=f"Q17 Incorrect Images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=btn_clicked,
        relief="flat",
        background="#fff")

    # Delay the placement of b0 by 1700 milliseconds (1.7 seconds)
    window.after(700, lambda: b1.place(
        x=389, y=21,
        width=607,
        height=108))

    score_label = Label(window, text="+0", font=("Times new roman", 35, "bold"), fg="#052158", bg="#ffffff")
    score_label.place(x=1300, y=20)

    window.resizable(False, False)
    sound()
    window.mainloop()


