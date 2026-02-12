from tkinter import *
from tkinter import messagebox
import mysql.connector
import pygame
import shared_data

def loginp():
    pygame.mixer.init()

    def btn_clicked():
        print("Button Clicked")


    def lsound():
        pygame.mixer.music.load("sounds/login.mp3")
        pygame.mixer.music.play(loops=0)

    def esound():
        pygame.mixer.music.load("sounds/error.mp3")
        pygame.mixer.music.play(loops=0)

    def regis():
        window.destroy()
        import registration
        registration.regisp()


    def back():
        window.destroy()
        import main
        main.mainp()


    def login():
        global mycursor, logged_in_user
        # Retrieve password from entry widget
        username = user.get().strip()
        password = code.get()

        if username == "" and password == "":
            messagebox.showerror("Error", "Enter Username and Password!")
        elif username == "":
            messagebox.showerror("Error", "Enter Username!")
        elif password == "":
            messagebox.showerror("Error", "Enter Password!")
        else:
            try:
                mydb = mysql.connector.connect(host="localhost", user="root", password="1234567890",
                                               database="account")
                mycursor = mydb.cursor()
            except:
                messagebox.showerror("Connection", "Database Connection Failed!")
            command = "use account"
            mycursor.execute(command)

            userstu = "student"
            userteach = "teacher"

            command = "select * from useracc where Username = %s and Password = %s and User = %s"
            mycursor.execute(command, (username, password, userstu))
            myresultS = mycursor.fetchone()

            command = "select * from useracc where Username = %s and Password = %s and User = %s"
            mycursor.execute(command, (username, password, userteach))
            myresultT = mycursor.fetchone()
            shared_data.registered_user=username

            if myresultS is not None:
                messagebox.showinfo("Log In", "Log In Successfully! S")
                logged_in_user = user.get()  # Store the logged-in username
                window.destroy()
                lsound()
                import category
                category.catp()

            elif myresultT is not None:
                messagebox.showinfo("Log In", "Log In Successfully! T")
                logged_in_user = user.get()  # Store the logged-in username
                window.destroy()
                lsound()
                import plot_app
                plot_app.plotappp()

            else:
                messagebox.showinfo("Error", "Invalid Username or Password!")
                esound()

    def toggle_password():
        if show_password_var.get():
            code.config(show="")
        else:
            code.config(show="*")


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

    background_img = PhotoImage(file=f"login images/background.png")
    background = canvas.create_image(
        720.0, 512.0,
        image=background_img)

    entry0_img = PhotoImage(file=f"login images/img_textBox0.png")
    entry0_bg = canvas.create_image(
        720,445,
        image=entry0_img)

    user = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 30))

    user.place(
        x=375, y=412,
        width=692.0,
        height=65)

    entry1_img = PhotoImage(file=f"login images/img_textBox1.png")
    entry1_bg = canvas.create_image(
        720, 605,
        image=entry1_img)

    code = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 30,),
        show="*")

    code.place(
        x=375, y=572,
        width=692.0,
        height=65)

    img0 = PhotoImage(file=f"login images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=login,
        relief="flat")

    b0.place(
        x=503, y=663,
        width=431,
        height=138)

    img1 = PhotoImage(file=f"login images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=regis,
        relief="flat")

    b1.place(
        x=497, y=870,
        width=430,
        height=143)

    img2 = PhotoImage(file=f"login images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat")

    b2.place(
        x=36, y=29,
        width=130,
        height=100)

    show_password_var = BooleanVar()
    show_password_check = Checkbutton(
        window,
        variable=show_password_var,
        command=toggle_password,
        bg="#ffffff",
        borderwidth=0,
        highlightthickness=0,
        relief="flat")

    show_password_check.place(x=1000, y=660)

    window.resizable(False, False)
    window.mainloop()
