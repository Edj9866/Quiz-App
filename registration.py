from tkinter import *
from tkinter import messagebox
import mysql.connector

def regisp():

    def btn_clicked():
        print("Button Clicked")

    def back():
        window.destroy()
        import login
        login.loginp()

    def registered():
        global mycursor, mydb
        fname = fn.get()
        mname = mn.get()
        lname = ln.get()
        bday = dob.get()
        username = user.get()
        password = code.get()
        useraccess = access.get()

        if useraccess.lower() != "student" and useraccess.lower() != "teacher":
            messagebox.showerror("Admin Code", "Input Admin Code Only (Student or Teacher)!")
        else:
            if useraccess == "" and username == "" and password == "" and fname == "" and mname == "" and lname == "" and bday:
                messagebox.showerror("Error", "Please Fill all the needed Information")
            elif username == "":
                messagebox.showerror("Error", "Input Username!")
            elif password == "":
                messagebox.showerror("Error", "Input Password!")

            else:
                try:
                    mydb = mysql.connector.connect(host="localhost", user="root", password="1234567890",
                                                   database="account")
                    mycursor = mydb.cursor()
                except:
                    messagebox.showerror("Connection", "Database Connection Failed!")

            command = "use account"
            mycursor.execute(command)

            command = "select * from useracc where Username = %s and Password = %s"
            mycursor.execute(command, (username, password))
            myresult = mycursor.fetchone()

            if myresult == None:
                command = "insert into useracc(firstname, middlename, lastname, bday, Username, Password, User) values (%s, %s, %s, %s, %s, %s, %s)"
                mycursor.execute(command, (fname, mname, lname, bday, username, password, useraccess))
                mydb.commit()
                mydb.close()
                if messagebox.askokcancel("Register", "You're In!"):
                    window.destroy()
                    import login
                    login.loginp()
                else:
                    pass
            else:
                messagebox.showinfo("Failed", "This Account is already existed!")

    def clear_all():
        fn.delete(0, END)
        mn.delete(0, END)
        ln.delete(0, END)
        dob.delete(0, END)
        user.delete(0, END)
        code.delete(0, END)
        access.delete(0, END)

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

    background_img = PhotoImage(file=f"registration images/background.png")
    background = canvas.create_image(
        720.0, 510.0,
        image=background_img)

    entry0_img = PhotoImage(file=f"registration images/img_textBox0.png")
    entry0_bg = canvas.create_image(
        952.0, 398.0,
        image=entry0_img)

    fn = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    fn.place(
        x=606.0, y=370,
        width=692.0,
        height=58)

    entry1_img = PhotoImage(file=f"registration images/img_textBox1.png")
    entry1_bg = canvas.create_image(
        952.0, 486.0,
        image=entry1_img)

    mn = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    mn.place(
        x=606.0, y=458,
        width=692.0,
        height=58)

    entry2_img = PhotoImage(file=f"registration images/img_textBox2.png")
    entry2_bg = canvas.create_image(
        952.0, 574.0,
        image=entry2_img)

    ln = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    ln.place(
        x=606.0, y=546,
        width=692.0,
        height=58)

    entry3_img = PhotoImage(file=f"registration images/img_textBox3.png")
    entry3_bg = canvas.create_image(
        952.0, 662.0,
        image=entry3_img)

    dob = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    dob.place(
        x=606.0, y=634,
        width=692.0,
        height=58)

    entry4_img = PhotoImage(file=f"registration images/img_textBox4.png")
    entry4_bg = canvas.create_image(
        952.0, 770.0,
        image=entry4_img)

    user = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    user.place(
        x=606.0, y=742,
        width=692.0,
        height=58)

    entry5_img = PhotoImage(file=f"registration images/img_textBox5.png")
    entry5_bg = canvas.create_image(
        952.0, 858.0,
        image=entry5_img)

    code = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    code.place(
        x=606.0, y=830,
        width=692.0,
        height=58)

    entry6_img = PhotoImage(file=f"registration images/img_textBox6.png")
    entry6_bg = canvas.create_image(
        952.0, 310.0,
        image=entry6_img)

    access = Entry(
        bd=0,
        bg="#1993ec",
        highlightthickness=0,
        font=("Impact", 24))

    access.place(
        x=610.0, y=280,
        width=692.0,
        height=58)

    img0 = PhotoImage(file=f"registration images/img0.png")
    b0 = Button(
        image=img0,
        borderwidth=0,
        highlightthickness=0,
        command=back,
        relief="flat")

    b0.place(
        x=63, y=31,
        width=88,
        height=75)

    img1 = PhotoImage(file=f"registration images/img1.png")
    b1 = Button(
        image=img1,
        borderwidth=0,
        highlightthickness=0,
        command=clear_all,
        relief="flat")

    b1.place(
        x=586, y=913,
        width=325,
        height=97)

    img2 = PhotoImage(file=f"registration images/img2.png")
    b2 = Button(
        image=img2,
        borderwidth=0,
        highlightthickness=0,
        command=registered,
        relief="flat")

    b2.place(
        x=995, y=913,
        width=325,
        height=97)

    window.resizable(False, False)
    window.mainloop()
