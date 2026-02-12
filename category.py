from tkinter import *
from tkinter import messagebox
import pygame

def catp():
    pygame.mixer.init()

    def sounds():
        pygame.mixer.music.load("sounds/piliin.mp3")
        pygame.mixer.music.play(loops=5)
    def btn_clicked():
        print("Button Clicked")


    def easy():
        window.destroy()
        import Q1
        Q1.Q1p()

    def medium():
        messagebox.showerror("Action Required","Please complete the easy level to proceed.")


    def hard():
        messagebox.showerror("Action Required", "Please complete the medium level to proceed.")


    def back():
        answer = messagebox.askquestion("Confirmation","Are you sure you want to exit?")
        if answer == 'yes':
            window.destroy()
            import login
            login.loginp()
        else:
            pass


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

    background_img = PhotoImage(file=f"Category images/background.png")
    background = canvas.create_image(
        720.0, 512,
        image=background_img)

    img0 = PhotoImage(file=f"Category images/img2.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=hard,
        relief="flat")

    b0.place(
        x=515, y=738,
        width=403,
        height=115)

    img1 = PhotoImage(file=f"Category images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=medium,
        relief="flat")

    b1.place(
        x=515, y=597,
        width=403,
        height=115)

    img2 = PhotoImage(file=f"Category images/img0.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=easy,
        relief="flat")

    b2.place(
        x=515, y=448,
        width=403,
        height=120)

    img3 = PhotoImage(file=f"Category images/img3.png")
    b3 = Button(
        image=img3,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat")

    b3.place(
        x=54, y=42,
        width=88,
        height=70)

    window.resizable(False, False)
    sounds()
    window.mainloop()
