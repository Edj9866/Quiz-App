from tkinter import *
import pygame
import mysql.connector as mysql
import shared_data

def Q20p():

    db = mysql.connect(
        host="localhost",
        user="root",
        password="1234567890",
        database="account"
    )
    mycursor = db.cursor()

    pygame.mixer.init()

    def sound():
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

        if myresult is None:
            mycursor.execute("INSERT INTO useracc (username,q20) VALUES (%s,10)", (registered_user,))
            db.commit()
            window.destroy()
            import Q20Correct
            Q20Correct.Q20corp()
        else:
            mycursor.execute("UPDATE useracc SET q20 = 10 where username = %s", (registered_user,))
            db.commit()
            db.close()
            window.destroy()
            import Q20Correct
            Q20Correct.Q20corp()

    def inco():
        registered_user = shared_data.registered_user
        command = "Select * from useracc where username = %s"
        mycursor.execute(command, (registered_user,))
        myresult = mycursor.fetchone()

        if myresult is None:  # rowcount magiging 1 kung nagawa ang INSERT query
            mycursor.execute("INSERT INTO useracc (username,q20) VALUES (%s,0)", (registered_user,))
            db.commit()
            window.destroy()
            import Q20Incorrect
            Q20Incorrect.Q20incop()
        else:
            mycursor.execute("UPDATE useracc SET q20 = 0 where username = %s", (registered_user,))
            db.commit()
            db.close()
            window.destroy()
            import Q20Incorrect
            Q20Incorrect.Q20incop()

    def update_timer():
        global timer_angle, timer_color
        timer_angle -= angle_increment
        remaining_time = timer_angle / 360 * timer_duration

        # Change color based on the remaining time
        if remaining_time > 20000:
            timer_color = "green3"  # Green for 30 to 20 seconds
        elif remaining_time > 10000:
            timer_color = "#ffff00"  # Yellow for 19 to 10 seconds
        else:
            timer_color = "#ff0000"  # Red for 9 to 0 seconds

        canvas.itemconfig(timer_arc, extent=-timer_angle, outline=timer_color, fill=timer_color)

        if timer_angle > 0:
            window.after(timer_interval, update_timer)
        else:
            registered_user = shared_data.registered_user
            command = "Select * from useracc where username = %s"
            mycursor.execute(command, (registered_user,))
            myresult = mycursor.fetchone()

            if myresult is None:  # rowcount magiging 1 kung nagawa ang INSERT query
                mycursor.execute("INSERT INTO useracc (username,q20) VALUES (%s,0)", (registered_user,))
                db.commit()
                window.destroy()
                import Q20Incorrect
                Q20Incorrect.Q20incop()
            else:
                mycursor.execute("UPDATE useracc SET q20 = 0 where username = %s", (registered_user,))
                db.commit()
                db.close()
                window.destroy()
                import Q20Incorrect
                Q20Incorrect.Q20incop()

    # Set up the main window
    window = Tk()
    window.title("Pearl of the Orient Quest: Exploring Philippines Hidden Gems")
    window.iconbitmap(r'C:\Users\Edjennelle Adriano\PycharmProjects\pythonProject\images\logo.ico')
    window.geometry("1440x1024+248+8")
    window.configure(bg="#ffffff")

    # Create a canvas
    canvas = Canvas(
        window,
        bg="#ffffff",
        height=1024,
        width=1440,
        bd=0,
        highlightthickness=0,
        relief="ridge")
    canvas.place(x=0, y=0)

    # Load images
    background_img = PhotoImage(file="Q20 Images/background.png")
    background = canvas.create_image(696.5, 504.5, image=background_img)

    img0 = PhotoImage(file="Q20 Images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat")
    b0.place(x=24, y=18, width=83, height=70)

    img1 = PhotoImage(file="Q20 Images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=inco,
        relief="flat",
        background="white")
    b1.place(x=690, y=351, width=591, height=115)

    img2 = PhotoImage(file="Q20 Images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=correct,
        relief="flat",
        background="white")
    b2.place(x=690, y=788, width=591, height=115)

    img3 = PhotoImage(file="Q20 Images/img3.png")
    b3 = Button(
        image=img3,
        borderwidth=0,
        highlightthickness=0,
        command=inco,
        relief="flat",
        background="white")
    b3.place(x=690, y=497, width=591, height=115)

    img4 = PhotoImage(file="Q20 Images/img4.png")
    b4 = Button(
        image=img4,
        borderwidth=0,
        highlightthickness=0,
        command=inco,
        relief="flat",
        background="white")
    b4.place(x=690, y=645, width=591, height=115)

    # Timer setup
    global timer_angle, angle_increment, timer_color
    timer_duration = 30000  # Duration of the timer in milliseconds (30 seconds)
    timer_interval = 100  # Interval for timer updates in milliseconds
    timer_angle = 360  # Initial angle for the timer arc
    angle_increment = 360 / (timer_duration / timer_interval)  # Calculate angle decrement per interval
    timer_color = "#00ff00"  # Initial color

    # Draw the timer arc to the right side of img1
    timer_arc = canvas.create_arc(1300, 351, 1400, 451, start=90, extent=-timer_angle, outline=timer_color, fill=timer_color, width=5)

    # Start the timer
    window.after(timer_interval, update_timer)

    window.resizable(False, False)
    sound()
    window.mainloop()

