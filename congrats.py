from tkinter import *
import pygame

def congratsp():

    def sound():
        pygame.mixer.init()
        pygame.mixer.music.load("sounds/congrats.mp3")
        pygame.mixer.music.play(loops=0)

    def btn_clicked():
        print("Button Clicked")

    def next():
        window.destroy()
        import category
        category.catp()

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

    background_img = PhotoImage(file=f"congrats images/background.png")
    background = canvas.create_image(
        720.0, 512.0,
        image=background_img)

    img0 = PhotoImage(file=f"congrats images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=next,
        relief="flat",
        background="#7DC2F4")

    b0.place(
        x=24, y=18,
        width=83,
        height=70)

    window.resizable(False, False)
    sound()
    window.mainloop()

if __name__ == "__main__":
    congratsp()
