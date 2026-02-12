from tkinter import *
import pygame
import mysql.connector as mysql
import shared_data

def Q2p():

    db = mysql.connect(
        host="localhost",
        user="root",
        password="1234567890",
        database="account"
    )
    mycursor = db.cursor()


    def sound():
        pygame.mixer.init()

        pygame.mixer.music.load("sounds/piliin.mp3")
        pygame.mixer.music.play(loops=0)


    def btn_clicked():
        print("Button Clicked")


    def back():
        window.destroy()
        import category
        category.catp()


    def correct():
        registered_user = shared_data.registered_user
        command = "Select * from useracc where username = %s"
        mycursor.execute(command, (registered_user,))
        myresult = mycursor.fetchone()

        if myresult is None:  # rowcount magiging 1 kung nagawa ang INSERT query
            # Bagong user ang na-insert
            mycursor.execute("INSERT INTO useracc (username,q2) VALUES (%s,4)", (registered_user,))
            db.commit()
            window.destroy()
            import Q2Correct
            Q2Correct.Q2corp()
        else:
            # Umiiral na user, kaya't kailangan na lamang i-update ang score
            mycursor.execute("UPDATE useracc SET q2 = 4 where username = %s", (registered_user,))
            db.commit()
            db.close()
            window.destroy()
            import Q2Correct
            Q2Correct.Q2corp()


    def inco():
        registered_user = shared_data.registered_user
        command = "Select * from useracc where username = %s"
        mycursor.execute(command, (registered_user,))
        myresult = mycursor.fetchone()

        if myresult is None:  # rowcount magiging 1 kung nagawa ang INSERT query
            # Bagong user ang na-insert
            mycursor.execute("INSERT INTO useracc (username,q2) VALUES (%s,0)", (registered_user,))
            db.commit()
            window.destroy()
            import Q2Incorrect
            Q2Incorrect.Q2incop()
        else:
            # Umiiral na user, kaya't kailangan na lamang i-update ang score
            mycursor.execute("UPDATE useracc SET q2 = 0 where username = %s", (registered_user,))
            db.commit()
            db.close()
            window.destroy()
            import Q2Incorrect
            Q2Incorrect.Q2incop()


    def update_timer():
        global timer_angle, timer_color
        timer_angle -= angle_increment
        remaining_time = timer_angle / 360 * timer_duration

        if remaining_time > 20000:
            timer_color = "green3"
        elif remaining_time > 10000:
            timer_color = "#ffff00"
        else:
            timer_color = "#ff0000"

        canvas.itemconfig(timer_arc, extent=-timer_angle, outline=timer_color, fill=timer_color)

        if timer_angle > 0:
            window.after(timer_interval, update_timer)
        else:
            registered_user = shared_data.registered_user
            command = "Select * from useracc where username = %s"
            mycursor.execute(command, (registered_user,))
            myresult = mycursor.fetchone()

            if myresult is None:  # rowcount magiging 1 kung nagawa ang INSERT query
                # Bagong user ang na-insert
                mycursor.execute("INSERT INTO useracc (username,q2) VALUES (%s,0)", (registered_user,))
                db.commit()
                window.destroy()
                import Q2Incorrect
                Q2Incorrect.Q2incop()
            else:
                # Umiiral na user, kaya't kailangan na lamang i-update ang score
                mycursor.execute("UPDATE useracc SET q2 = 0 where username = %s", (registered_user,))
                db.commit()
                db.close()
                window.destroy()
                import Q2Incorrect
                Q2Incorrect.Q2incop()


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

    img0 = PhotoImage(file=f"Q2 Images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=inco,
        relief="flat",
        background="white")

    b0.place(
        x=690, y=497,
        width=595,
        height=115)

    img1 = PhotoImage(file=f"Q2 Images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=inco,
        relief="flat",
        background="white")

    b1.place(
        x=690, y=788,
        width=595,
        height=115)

    img2 = PhotoImage(file=f"Q2 Images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=inco,
        relief="flat",
        background="white")

    b2.place(
        x=690, y=351,
        width=595,
        height=115)

    img4 = PhotoImage(file=f"Q2 Images/img4.png")
    b4 = Button(
        image=img4,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat",
        background="white")

    b4.place(
        x=24, y=18,
        width=130,
        height=100)

    img3 = PhotoImage(file=f"Q2 Images/img3.png")
    b3 = Button(
        image=img3,
        borderwidth=0,
        highlightthickness=0,
        command=correct,
        relief="flat",
        background="white")

    b3.place(
        x=690, y=645,
        width=595,
        height=115)

    background_img = PhotoImage(file=f"Q2 Images/background.png")
    background = canvas.create_image(
        712.0, 510.5,
        image=background_img)

    # Timer setup
    global timer_angle, angle_increment, timer_color
    timer_duration = 30000
    timer_interval = 100
    timer_angle = 360
    angle_increment = 360 / (timer_duration / timer_interval)
    timer_color = "#00ff00"

    timer_arc = canvas.create_arc(1300, 351, 1400, 451, start=90, extent=-timer_angle, outline=timer_color,
                                  fill=timer_color, width=5)
    window.after(timer_interval, update_timer)

    window.resizable(False, False)
    sound()
    window.mainloop()

# Call the function to run the app
Q2p()
