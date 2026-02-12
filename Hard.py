from tkinter import *

def hardp():

    def btn_clicked():
        print("Button Clicked")


    def easy():
        window.destroy()
        import Q1
        Q1.Q1p()


    def medium():
        window.destroy()
        import Q6
        Q6.Q6p()


    def hard():
        window.destroy()
        import Q11
        Q11.Q11p()

    def back():
        window.destroy()
        import login
        login.loginp()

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

    background_img = PhotoImage(file=f"Hard Images/background.png")
    background = canvas.create_image(
        720.0, 513.0,
        image=background_img)

    img2 = PhotoImage(file=f"Hard Images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=hard,
        relief="flat")

    b2.place(
        x=485, y=718,
        width=471,
        height=157)

    img1 = PhotoImage(file=f"Hard Images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=medium,
        relief="flat")

    b1.place(
        x=492, y=574,
        width=449,
        height=161)

    img0 = PhotoImage(file=f"Hard Images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=easy,
        relief="flat")

    b0.place(
        x=491, y=430,
        width=449,
        height=156)

    img3 = PhotoImage(file=f"Hard Images/img3.png")
    b3 = Button(
        image=img3,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat")

    b3.place(
        x=41, y=24,
        width=129,
        height=105)
    window.resizable(False, False)
    window.mainloop()

if __name__ == "__main__":
        hardp()
