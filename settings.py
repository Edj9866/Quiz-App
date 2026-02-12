from tkinter import *
from tkinter import messagebox

def setp():
    def btn_clicked():
        print("Button Clicked")

    def back():
        window.destroy()
        import main
        main.mainp()

    def logout():
        if messagebox.askyesno("Confirm Logout", "Are you sure you want to logout?"):
            window.destroy()
            import login
            login.loginp()

    def credits():
        window.destroy()
        import credits
        credits.creditsp()

    def about():
        window.destroy()
        import aboutus
        aboutus.aboutusp()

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

    background_img = PhotoImage(file=f"settings images/background.png")
    background = canvas.create_image(
        721.5, 512.0,
        image=background_img)

    img0 = PhotoImage(file=f"settings images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=about,
        relief="flat",
        background="#7DC2F4")

    b0.place(
        x=552, y=624,
        width=357,
        height=115)

    img1 = PhotoImage(file=f"settings images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=credits,
        relief="flat",
        background="#7DC2F4")

    b1.place(
        x=553, y=447,
        width=357,
        height=115)

    img2 = PhotoImage(file=f"settings images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat",
        background="#7DC2F4")

    b2.place(
        x=24, y=18,
        width=83,
        height=70)

    img3 = PhotoImage(file=f"settings images/img3.png")
    b3 = Button(
        image=img3,
        borderwidth=0,
        highlightthickness=0,
        command=logout,
        relief="flat",
        background="#7DC2F4")

    b3.place(
        x=1276, y=865,
        width=123,
        height=116)

    window.resizable(False, False)
    window.mainloop()
